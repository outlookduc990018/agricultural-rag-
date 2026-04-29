from __future__ import annotations

from dataclasses import dataclass
import json
import os
from typing import Protocol
from urllib.error import URLError
from urllib.request import Request, urlopen


class LLMClient(Protocol):
    model_name: str

    def complete(self, *, system_prompt: str, question: str, context: str) -> str:
        ...


@dataclass
class OfflineGroundedClient:
    model_name: str = "offline-grounded-baseline"

    def complete(self, *, system_prompt: str, question: str, context: str) -> str:
        if not context.strip():
            return "I could not find enough grounded agriculture context to answer this question."

        evidence_lines = [line.strip() for line in context.splitlines() if line.strip()]
        content_lines = [
            line
            for line in evidence_lines
            if not line.startswith("[")
            and not line.startswith("source:")
            and not line.startswith("chunk_id:")
            and not line.startswith("score:")
        ]
        first_evidence = content_lines[0] if content_lines else context.strip().splitlines()[-1]
        return (
            "Grounded answer: "
            f"{first_evidence} "
            "Use this as a starting point and verify against local field observations."
        )


@dataclass
class OpenAICompatibleClient:
    api_key: str
    base_url: str
    model_name: str = "mimo-v2.5"
    timeout_seconds: int = 60

    @classmethod
    def from_env(cls) -> "OpenAICompatibleClient":
        api_key = os.getenv("MIMO_API_KEY") or os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("Set MIMO_API_KEY or OPENAI_API_KEY to enable hosted generation.")
        base_url = os.getenv("MIMO_BASE_URL", "https://api.openai.com/v1")
        model = os.getenv("MIMO_MODEL", "mimo-v2.5")
        return cls(api_key=api_key, base_url=base_url.rstrip("/"), model_name=model)

    def complete(self, *, system_prompt: str, question: str, context: str) -> str:
        payload = {
            "model": self.model_name,
            "messages": [
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": (
                        "Question:\n"
                        f"{question}\n\nRetrieved agriculture context:\n{context}\n\n"
                        "Return a concise answer with source references."
                    ),
                },
            ],
            "temperature": 0.2,
        }
        request = Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                data = json.loads(response.read().decode("utf-8"))
        except URLError as exc:
            raise RuntimeError(f"Hosted generation request failed: {exc}") from exc
        return data["choices"][0]["message"]["content"].strip()
