from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re
from typing import Iterable

_TOKEN_RE = re.compile(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]")
_TITLE_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


@dataclass(frozen=True)
class DocumentChunk:
    chunk_id: str
    source: str
    title: str
    text: str
    tokens: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if not self.tokens:
            object.__setattr__(self, "tokens", tuple(tokenize(self.text)))


def tokenize(text: str) -> list[str]:
    """Tokenize mixed Chinese and English agriculture text without external deps."""
    return [token.lower() for token in _TOKEN_RE.findall(text)]


def extract_title(text: str, fallback: str) -> str:
    clean_text = text.lstrip("\ufeff")
    match = _TITLE_RE.search(clean_text)
    if match:
        return match.group(1).strip()
    return Path(fallback).stem.replace("_", " ").title()


def chunk_text(
    text: str,
    *,
    source: str,
    title: str | None = None,
    chunk_size: int = 220,
    overlap: int = 40,
) -> list[DocumentChunk]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0:
        raise ValueError("overlap must be non-negative")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    normalized = " ".join(text.lstrip("\ufeff").split())
    tokens = tokenize(normalized)
    resolved_title = title or extract_title(text, source)
    if not tokens:
        return []

    chunks: list[DocumentChunk] = []
    start = 0
    index = 0
    while start < len(tokens):
        end = min(start + chunk_size, len(tokens))
        chunk_tokens = tuple(tokens[start:end])
        chunk_body = _slice_text_by_tokens(normalized, chunk_tokens)
        chunks.append(
            DocumentChunk(
                chunk_id=f"{source}#{index}",
                source=source,
                title=resolved_title,
                text=chunk_body,
                tokens=chunk_tokens,
            )
        )
        if end == len(tokens):
            break
        start = end - overlap
        index += 1
    return chunks


def _slice_text_by_tokens(text: str, tokens: tuple[str, ...]) -> str:
    if not tokens:
        return ""
    words = text.split()
    if len(words) >= len(tokens) / 2:
        return " ".join(words[: len(tokens) + 24])
    return " ".join(tokens)


def load_corpus(
    paths: Iterable[str | Path],
    *,
    chunk_size: int = 220,
    overlap: int = 40,
) -> list[DocumentChunk]:
    chunks: list[DocumentChunk] = []
    for path_like in paths:
        path = Path(path_like)
        if path.is_dir():
            files = sorted(
                file
                for file in path.rglob("*")
                if file.suffix.lower() in {".md", ".txt"} and file.is_file()
            )
        else:
            files = [path]
        for file in files:
            text = file.read_text(encoding="utf-8-sig")
            relative_source = file.as_posix()
            chunks.extend(
                chunk_text(
                    text,
                    source=relative_source,
                    title=extract_title(text, file.name),
                    chunk_size=chunk_size,
                    overlap=overlap,
                )
            )
    return chunks
