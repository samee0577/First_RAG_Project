# First RAG Project

A basic Retrieval-Augmented Generation (RAG) pipeline built as a hands-on learning project — indexing documents into a vector store and answering questions grounded in their content using an LLM.

query1: 
<img width="1568" height="479" alt="image" src="https://github.com/user-attachments/assets/fcb5d312-6f63-4d0c-abf2-e6361fde482d" />

query2:
<img width="985" height="416" alt="image" src="https://github.com/user-attachments/assets/44ed9593-2fbc-446e-bcb4-1f6b0c2a4255" />

## What it does

Loads documents (PDF, with some experimentation on text and Excel files), splits them into chunks, embeds those chunks, and stores them in a vector database for retrieval. Retrieved chunks are then passed to an LLM to generate a grounded answer to a user's query.

> Note: text/Excel support was tested through chunking and embedding but not taken all the way to generation — PDF is the primary, complete path.

## Pipeline

```
Document (PDF) → Chunking → Embedding → ChromaDB (vector store) → Retrieval → LLM → Answer
```

- **Document loading:** PDFs (primary), with initial experiments on text and Excel files
- **Chunking:** splits documents into smaller passages before embedding
- **Embedding model:** [`sentence-transformers/all-MiniLM-L6-v2`](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) — a lightweight, fast open-source embedding model
- **Vector store:** [ChromaDB](https://www.trychroma.com/)
- **LLM:** `openai/gpt-oss-20b`, served via [Groq](https://groq.com/) for fast inference

## Setup

This project uses [`uv`](https://docs.astral.sh/uv/) for dependency management.

```bash
# clone the repo
git clone https://github.com/samee0577/First_RAG_Project.git
cd First_RAG_Project

# install dependencies
uv sync
```

You'll need a Groq API key set as an environment variable to run generation:

```bash
export GROQ_API_KEY=your_key_here
```

## Usage

Open the notebook in `notebook/` and run through the cells top to bottom:

```bash
uv run jupyter notebook
```

This will:
1. Load and chunk a PDF from `data/`
2. Embed the chunks using MiniLM
3. Store embeddings in ChromaDB
4. Retrieve relevant chunks for a query
5. Generate an answer using `openai/gpt-oss-20b` via Groq

## Project structure

```
├── data/                  # sample source documents
├── notebook/               # exploratory RAG pipeline notebook
├── src/rag_langchain/       # core pipeline code
├── pyproject.toml
└── requirements.txt
```

## What this project demonstrates

- End-to-end RAG pipeline: loading → chunking → embedding → vector storage → retrieval → generation
- Working with LangChain, ChromaDB, and SentenceTransformers
- Using a fast open-weight LLM (via Groq) for generation

## Limitations / next steps

- Text and Excel loading were tested only through the embedding stage, not full generation
- No chunk-size/overlap tuning experiments yet
- No evaluation of retrieval quality (e.g. precision/recall on retrieved chunks)
- Not deployed — run locally via the notebook
- Possible next steps: add a simple CLI or Streamlit UI, support multiple file types end-to-end, experiment with chunk size and retrieval top-k

## Why this project

Built as a first hands-on introduction to RAG systems — not part of my core focus, but an area I'm actively exploring outside my primary stack.
