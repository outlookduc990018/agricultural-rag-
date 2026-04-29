from __future__ import annotations

from pathlib import Path

from agri_mimo_rag.agents.pest_diagnosis import diagnose_pest_or_disease
from agri_mimo_rag.corpus import load_corpus
from agri_mimo_rag.rag import AgriRagAssistant
from agri_mimo_rag.retrieval import BM25Retriever

try:
    from fastapi import FastAPI
    from pydantic import BaseModel
except ImportError as exc:  # pragma: no cover
    raise RuntimeError("Install API dependencies with: pip install -e .[api]") from exc


class AskRequest(BaseModel):
    question: str
    top_k: int = 4


class DiagnoseRequest(BaseModel):
    crop: str
    symptoms: str
    field_context: str = ""


app = FastAPI(
    title="Agri MiMo RAG",
    description="Open-source agriculture RAG assistant designed for MiMo long-context workflows.",
    version="0.1.0",
)

_ASSISTANT: AgriRagAssistant | None = None


def get_assistant() -> AgriRagAssistant:
    global _ASSISTANT
    if _ASSISTANT is None:
        chunks = load_corpus([Path("data/sample_corpus")])
        _ASSISTANT = AgriRagAssistant(BM25Retriever(chunks))
    return _ASSISTANT


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/ask")
def ask(request: AskRequest) -> dict[str, object]:
    response = get_assistant().answer(request.question, top_k=request.top_k)
    return {
        "answer": response.answer,
        "model": response.model,
        "citations": [citation.__dict__ for citation in response.citations],
    }


@app.post("/diagnose")
def diagnose(request: DiagnoseRequest) -> dict[str, object]:
    candidates = diagnose_pest_or_disease(
        crop=request.crop,
        symptoms=request.symptoms,
        field_context=request.field_context,
    )
    return {"candidates": [candidate.__dict__ for candidate in candidates]}
