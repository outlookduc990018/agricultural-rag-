FROM python:3.12-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app/src

COPY pyproject.toml requirements.txt README.md ./
COPY src ./src
COPY data ./data

RUN pip install --no-cache-dir -e .[api]

EXPOSE 8000
CMD ["uvicorn", "agri_mimo_rag.api:app", "--host", "0.0.0.0", "--port", "8000"]
