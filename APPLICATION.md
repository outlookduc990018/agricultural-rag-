# MiMo Orbit Million-Billion Token Plan Application Draft

Applicant: `YOUR_NAME`  
Email: `YOUR_EMAIL`  
GitHub: `YOUR_GITHUB_PROFILE`  
Repository: `YOUR_REPOSITORY_URL`  
Requested tier: Max tier, 1.6B Credits  
Usage period: May to June 2026

## Project Name

Agri MiMo RAG: a lightweight open-source agriculture RAG assistant built for MiMo-V2.5 1M context workflows.

## Project Background

Agriculture knowledge is highly fragmented across textbooks, extension bulletins, local manuals, pest scouting records, experiment tables, and research papers. Researchers and grassroots extension workers often need to connect crop stage, symptoms, soil conditions, weather, and management history before making a recommendation. Generic chatbots can answer fluently, but they frequently miss domain constraints, cite no evidence, or mix unsupported assumptions into field guidance.

I am building an open-source agriculture RAG assistant to make this workflow more grounded and affordable. The first public MVP is already available in this repository: it includes corpus loading, mixed Chinese/English chunking, BM25 retrieval, citation packaging, a CLI, a FastAPI service, Docker support, tests, sample agriculture notes, and two agent workflows for experiment reports and pest or disease triage.

## Why MiMo Is Necessary

MiMo-V2.5's 1M-token context window is especially valuable for agriculture documents because long manuals and textbooks contain cross-chapter dependencies. For example, a rice blast recommendation may need disease symptoms, variety resistance, nitrogen management, field humidity, growth stage, and fungicide timing. Short-context workflows often split these signals into disconnected chunks.

MiMo will be used for four high-token development tracks:

| Track | Planned Use | Why MiMo Fits | Estimated Credits |
| --- | --- | --- | --- |
| Authorized knowledge structuring | Extract concepts, crop-stage rules, disease signals, and management constraints from licensed or public agriculture manuals | 1M context can process whole long documents and preserve cross-section relationships | 600M |
| RAG evaluation | Generate and judge 5,000 agriculture QA cases across crops, pathology, soil fertility, and field management | Strong Chinese reasoning and long retrieved context make automated review more reliable | 500M |
| Agent development | Stress-test experiment-report and pest-diagnosis agents through multi-turn scenarios | Long context memory helps preserve experiment procedure, symptoms, and field history | 300M |
| Community pilot | Offer limited free hosted usage to early testers and collect failure cases | Real user feedback is the fastest way to improve an open-source vertical assistant | 200M |

## Current Repository Evidence

The project is not only a proposal. The initial public artifact already includes:

- `src/agri_mimo_rag/corpus.py`: agriculture corpus loading and mixed-language chunking.
- `src/agri_mimo_rag/retrieval.py`: BM25 retrieval without heavy dependencies.
- `src/agri_mimo_rag/rag.py`: grounded answer orchestration with citations.
- `src/agri_mimo_rag/llm.py`: offline baseline plus OpenAI-compatible MiMo client adapter.
- `src/agri_mimo_rag/api.py`: FastAPI service for demos.
- `src/agri_mimo_rag/agents/`: experiment report and pest diagnosis workflows.
- `tests/`: unit tests for chunking, retrieval, RAG, and agents.
- `Dockerfile`: one-command deployment path.

This makes the Max-tier request easier to evaluate: reviewers can clone, run tests, and inspect the project direction immediately.

## Development Timeline

- May 1 to May 10: expand ingestion for PDF/DOCX/Markdown, add table-aware chunking, and build the first authorized agriculture knowledge base.
- May 11 to May 25: build RAG evaluation scripts, generate QA test sets, and compare chunking and retrieval strategies.
- May 26 to June 10: improve the experiment-report and pest-diagnosis agents, run pilot testing, and document failure cases.
- Before June 15: publish the complete code, data ingestion guides, reproducible evaluation notes, Docker image, and a technical blog post.

## Open-Source and Compliance Commitment

All code will be released under the MIT license. The repository will not redistribute copyrighted textbooks or proprietary data. Public datasets will be used only when the license permits redistribution; otherwise the repository will provide ingestion scripts so users can process their own documents locally.

## Expected Deliverables

1. A one-command deployable agriculture RAG assistant.
2. A reproducible pipeline for authorized long-document agriculture knowledge extraction.
3. A practical evaluation set and benchmark report for vertical-domain RAG in Chinese agriculture scenarios.
4. A technical blog: "Best Practices for Vertical Agriculture RAG with MiMo 1M Context".
5. Community documentation for researchers and extension workers.

## Ecosystem Contribution

This project will provide a concrete MiMo vertical-domain reference implementation. I will share implementation notes on GitHub and Chinese developer platforms, contribute prompt and evaluation patterns back to the MiMo community, and keep the repository open for issues and pull requests.
