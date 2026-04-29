# Agri MiMo RAG

Agri MiMo RAG is an open-source agriculture retrieval-augmented generation assistant designed to showcase how MiMo-V2.5 long-context models can support vertical-domain knowledge work. It targets agriculture researchers, county-level extension workers, and small research teams that need grounded answers from agronomy notes, experiment reports, pest scouting records, and public technical manuals.

The repository is intentionally useful before any hosted model key is configured: it includes a dependency-light BM25 retriever, a grounded offline answer baseline, a FastAPI service, a CLI, sample agriculture notes, and two agent workflows for experiment reports and pest or disease triage. When a MiMo-compatible API key is available, the same context pack can be sent to a hosted long-context model.

## Why This Helps a MiMo Max Application

This project turns the application idea into a concrete, auditable artifact:

- It demonstrates an agriculture-specific RAG pipeline rather than a generic chat demo.
- It includes runnable code, tests, Docker support, and example corpus files.
- It is structured for MiMo's 1M-token context window: corpus loading, long context packaging, and OpenAI-compatible hosted generation are separated cleanly.
- It avoids risky data claims. The sample corpus is self-authored; future larger datasets should use public-domain, licensed, or user-owned documents.
- It gives reviewers a credible path from MVP to Max-tier token usage: long-document structuring, evaluation set generation, agent testing, and community pilots.

## Features

- Standard-library BM25 retrieval for Chinese and English mixed agriculture text.
- Citation-aware answer objects with source, title, chunk id, and retrieval score.
- Optional OpenAI-compatible hosted generation via `MIMO_API_KEY`, `MIMO_BASE_URL`, and `MIMO_MODEL`.
- FastAPI endpoints: `/health`, `/ask`, and `/diagnose`.
- CLI commands: `ask`, `diagnose`, and `report`.
- Agent workflow examples:
  - experiment report drafting from crop, treatments, and observations;
  - pest or disease candidate ranking from symptoms and field context.
- Unit tests for chunking, retrieval, RAG answers, and agents.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .[api,dev]
$env:PYTHONPATH='src'
python -m unittest discover -s tests
```

Ask a grounded offline question:

```powershell
python -m agri_mimo_rag.cli ask "How should I identify rice blast after humid weather?" --corpus data/sample_corpus
```

Run the API:

```powershell
uvicorn agri_mimo_rag.api:app --reload
```

Then open `http://127.0.0.1:8000/docs`.

## Optional MiMo-Compatible Generation

If MiMo exposes an OpenAI-compatible chat completions endpoint, configure:

```powershell
$env:MIMO_API_KEY='your-key'
$env:MIMO_BASE_URL='https://your-mimo-compatible-endpoint/v1'
$env:MIMO_MODEL='mimo-v2.5'
python -m agri_mimo_rag.cli ask "Summarize maize nitrogen deficiency diagnosis" --hosted
```

The offline baseline remains available for demos and tests when no key is present.

## Docker

```powershell
docker build -t agri-mimo-rag .
docker run --rm -p 8000:8000 agri-mimo-rag
```

## Project Layout

```text
src/agri_mimo_rag/
  corpus.py              # loading, title extraction, mixed-language chunking
  retrieval.py           # dependency-light BM25 retriever
  rag.py                 # grounded answer orchestration and citation packaging
  llm.py                 # offline baseline and OpenAI-compatible client
  api.py                 # FastAPI service
  cli.py                 # command-line workflows
  agents/
    experiment_report.py # experiment report drafting helper
    pest_diagnosis.py    # symptom-based candidate ranking helper
```

## Data and License Notes

This repository ships only self-authored sample notes under `data/sample_corpus`. Do not upload copyrighted textbooks, manuals, papers, or proprietary field data unless you have the right to redistribute them. For a public demo repository, prefer:

- open government extension bulletins with clear reuse terms;
- public-domain agronomy materials;
- abstracts or metadata where full text cannot be redistributed;
- private local ingestion scripts that users run against their own documents.

## Roadmap

- PDF and DOCX ingestion with table-aware chunking.
- Evaluation set generation for crop cultivation, plant pathology, soil fertility, and pest management.
- Hybrid retrieval with embeddings and BM25 fusion.
- MiMo long-context knowledge graph extraction from authorized long documents.
- Community pilot templates for extension workers and research groups.

## Application Materials

See [APPLICATION.md](APPLICATION.md) for a polished MiMo Max-tier application draft that references this repository as proof of execution.

## License

MIT
