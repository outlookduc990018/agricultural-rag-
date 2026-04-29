from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import math

from agri_mimo_rag.corpus import DocumentChunk, tokenize


@dataclass(frozen=True)
class SearchResult:
    chunk: DocumentChunk
    score: float


class BM25Retriever:
    def __init__(self, chunks: list[DocumentChunk], *, k1: float = 1.5, b: float = 0.75) -> None:
        self.chunks = chunks
        self.k1 = k1
        self.b = b
        self._term_frequencies = [Counter(chunk.tokens) for chunk in chunks]
        self._doc_frequencies = Counter(
            token for chunk in chunks for token in set(chunk.tokens)
        )
        self._avg_doc_length = (
            sum(len(chunk.tokens) for chunk in chunks) / len(chunks) if chunks else 0.0
        )

    def search(self, query: str, *, top_k: int = 5) -> list[SearchResult]:
        if top_k <= 0 or not self.chunks:
            return []
        query_terms = tokenize(query)
        if not query_terms:
            return []

        scored: list[SearchResult] = []
        for chunk, term_frequency in zip(self.chunks, self._term_frequencies, strict=True):
            score = self._score(query_terms, chunk, term_frequency)
            if score > 0:
                scored.append(SearchResult(chunk=chunk, score=score))

        scored.sort(key=lambda result: result.score, reverse=True)
        return scored[:top_k]

    def _score(
        self,
        query_terms: list[str],
        chunk: DocumentChunk,
        term_frequency: Counter[str],
    ) -> float:
        if not chunk.tokens:
            return 0.0
        score = 0.0
        doc_count = len(self.chunks)
        doc_length = len(chunk.tokens)
        avg_length = self._avg_doc_length or 1.0

        for term in query_terms:
            frequency = term_frequency.get(term, 0)
            if frequency == 0:
                continue
            containing_docs = self._doc_frequencies.get(term, 0)
            idf = math.log(1 + (doc_count - containing_docs + 0.5) / (containing_docs + 0.5))
            denominator = frequency + self.k1 * (1 - self.b + self.b * doc_length / avg_length)
            score += idf * frequency * (self.k1 + 1) / denominator
        return score
