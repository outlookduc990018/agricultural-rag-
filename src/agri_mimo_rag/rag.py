from __future__ import annotations

from dataclasses import dataclass

from agri_mimo_rag.corpus import DocumentChunk
from agri_mimo_rag.llm import LLMClient, OfflineGroundedClient
from agri_mimo_rag.retrieval import BM25Retriever, SearchResult


@dataclass(frozen=True)
class Citation:
    source: str
    title: str
    chunk_id: str
    score: float


@dataclass(frozen=True)
class RagResponse:
    answer: str
    citations: list[Citation]
    context: str
    model: str


class AgriRagAssistant:
    def __init__(
        self,
        retriever: BM25Retriever,
        *,
        llm: LLMClient | None = None,
        system_prompt: str | None = None,
    ) -> None:
        self.retriever = retriever
        self.llm = llm or OfflineGroundedClient()
        self.system_prompt = system_prompt or DEFAULT_SYSTEM_PROMPT

    def answer(self, question: str, *, top_k: int = 5) -> RagResponse:
        results = self.retriever.search(question, top_k=top_k)
        context = build_context(results)
        answer = self.llm.complete(
            system_prompt=self.system_prompt,
            question=question,
            context=context,
        )
        return RagResponse(
            answer=answer,
            citations=[
                Citation(
                    source=result.chunk.source,
                    title=result.chunk.title,
                    chunk_id=result.chunk.chunk_id,
                    score=result.score,
                )
                for result in results
            ],
            context=context,
            model=self.llm.model_name,
        )


def build_context(results: list[SearchResult]) -> str:
    blocks = []
    for index, result in enumerate(results, start=1):
        chunk: DocumentChunk = result.chunk
        blocks.append(
            "\n".join(
                [
                    f"[{index}] {chunk.title}",
                    f"source: {chunk.source}",
                    f"chunk_id: {chunk.chunk_id}",
                    f"score: {result.score:.4f}",
                    chunk.text,
                ]
            )
        )
    return "\n\n".join(blocks)


DEFAULT_SYSTEM_PROMPT = """You are an agriculture RAG assistant for researchers and extension workers.
Answer only from the retrieved context. If the context is insufficient, say what is missing.
Prioritize actionable agronomic guidance, cite sources, and avoid unsupported diagnosis."""
