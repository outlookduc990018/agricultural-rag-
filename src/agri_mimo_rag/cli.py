from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from agri_mimo_rag.agents.experiment_report import build_experiment_report
from agri_mimo_rag.agents.pest_diagnosis import diagnose_pest_or_disease
from agri_mimo_rag.corpus import load_corpus
from agri_mimo_rag.llm import OpenAICompatibleClient
from agri_mimo_rag.rag import AgriRagAssistant
from agri_mimo_rag.retrieval import BM25Retriever


def main() -> None:
    _configure_stdout()
    parser = argparse.ArgumentParser(description="Agriculture MiMo RAG assistant")
    subparsers = parser.add_subparsers(dest="command", required=True)

    ask = subparsers.add_parser("ask", help="Ask a grounded agriculture question")
    ask.add_argument("question")
    ask.add_argument("--corpus", default="data/sample_corpus", help="Directory or file corpus path")
    ask.add_argument("--top-k", type=int, default=4)
    ask.add_argument("--hosted", action="store_true", help="Use MIMO_API_KEY/OpenAI-compatible API")

    diagnose = subparsers.add_parser("diagnose", help="Rank likely pest or disease candidates")
    diagnose.add_argument("--crop", required=True)
    diagnose.add_argument("--symptoms", required=True)
    diagnose.add_argument("--field-context", default="")

    report = subparsers.add_parser("report", help="Draft an experiment report")
    report.add_argument("--crop", required=True)
    report.add_argument("--objective", required=True)
    report.add_argument("--treatment", action="append", required=True)
    report.add_argument("--observation", action="append", required=True)
    report.add_argument("--site", default="field site not specified")

    args = parser.parse_args()
    if args.command == "ask":
        chunks = load_corpus([Path(args.corpus)])
        llm = OpenAICompatibleClient.from_env() if args.hosted else None
        assistant = AgriRagAssistant(BM25Retriever(chunks), llm=llm)
        response = assistant.answer(args.question, top_k=args.top_k)
        print(json.dumps(_response_to_dict(response), ensure_ascii=False, indent=2))
    elif args.command == "diagnose":
        candidates = diagnose_pest_or_disease(
            crop=args.crop,
            symptoms=args.symptoms,
            field_context=args.field_context,
        )
        print(json.dumps([candidate.__dict__ for candidate in candidates], ensure_ascii=False, indent=2))
    elif args.command == "report":
        print(
            build_experiment_report(
                crop=args.crop,
                objective=args.objective,
                treatments=args.treatment,
                observations=args.observation,
                site=args.site,
            )
        )


def _configure_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")


def _response_to_dict(response):
    return {
        "answer": response.answer,
        "model": response.model,
        "citations": [citation.__dict__ for citation in response.citations],
    }


if __name__ == "__main__":
    main()
