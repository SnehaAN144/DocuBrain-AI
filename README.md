<div align="center">

# DocuBrain-AI

**Turn insurance PDFs into a searchable collection and a validated claims dataset.**

[Quick start](#quick-start) · [Dashboard tour](#dashboard-tour) · [How it works](#how-it-works) · [API](#api) · [Troubleshooting](#troubleshooting)

</div>

Start with **44 sample PDFs across 5 claims**. Look up a diagnosis in the source documents, compare billed and approved amounts across claims, or open the exported CSV in Excel.

| I want to… | Where to go | What to try |
|---|---|---|
| Find evidence in a PDF | **Document Q&A** | What diagnosis is mentioned in the claim documents? |
| Compare claims | **Dynamic Query Assistant** | Show the top 3 claims by total claim amount. |
| Inspect one record | **Claim Records** | Load `CLM2024002193`. |
| Understand an agent response | **Agent Audit Trail** | Check the selected tool and whether the request was allowed. |

## Quick start

These commands use **Windows PowerShell**. Open the project folder in VS Code and start in the directory containing `main.py`.

You'll need Python 3.11 or later (tested with 3.13), Node.js 22.12+ with npm, and an OpenAI API key for live embeddings, extraction, and chat.

### 1. Install the dependencies

If you already have a working `.venv`, skip the first command.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npm.cmd --prefix frontend ci
```

### 2. Configure OpenAI

Create a local settings file if you don't already have one.

```powershell
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

Open `.env` and replace `your_key_here` with your own API key. The app supplies both model defaults automatically.

| Variable | Default |
|---|---|
| `OPENAI_API_KEY` | Required for live requests |
| `OPENAI_EMBEDDING_MODEL` | `text-embedding-3-small` |
| `OPENAI_CHAT_MODEL` | `gpt-4.1-mini` |

> [!IMPORTANT]
> Keep your key in `.env` and leave `.env.example` as a placeholder. Live requests can incur charges and send document text or claim details to OpenAI. Use the samples for your first run. Git tracks files under `data/raw/`, so keep private records out of that folder.

### 3. Build the sample dataset

Run the pipeline once before opening the dashboard on a fresh checkout. This creates the CSV that the dashboard reads.

```powershell
.\.venv\Scripts\python.exe main.py
```

With the included samples, look for `Loaded 99 valid chunks from 5 file(s)`. Then check that `data/output/claim_dataset.csv` contains five claim rows. If you see `OPENAI_API_KEY is not set`, the app skipped live processing.

### 4. Start the dashboard

Keep **two terminals** open in the project root.

**Terminal 1 · FastAPI**

```powershell
.\.venv\Scripts\python.exe -m uvicorn src.api.app:app --host 127.0.0.1 --port 8001
```

**Terminal 2 · React**

```powershell
npm.cmd --prefix frontend run dev -- --host 127.0.0.1 --port 5173
```

Open **[DocuBrain-AI](http://127.0.0.1:5173/)**. Set **API Base URL** to `http://127.0.0.1:8001` and click **Refresh**. Look for **API** → `ok` and **Claims** → `5`.

> [!TIP]
> Coming back later? Repeat step 4. Press **Ctrl+C** in each terminal to stop the servers.

## Dashboard tour

1. **Inspect a claim.** In **Claim Records**, enter `CLM2024002193` and click **Load Claim**. Compare the total and approved amounts in the returned record.
2. **Ask about the documents.** In **Document Q&A**, choose *What is the total claim amount?* and click **Ask RAG**. Check the claim IDs listed in `sources`. The claim lookup above does not filter this search.
3. **Compare records.** In **Dynamic Query Assistant**, enter *Show claims where approved amount is less than total claim amount* and click **Ask Agent**. Review **Final Answer** and the returned rows.
4. **Check the decision.** Open **Agent Audit Trail** to see the request, selected tool, and safety status. Try *Delete rejected claims from the dataset* to see the read-only agent block a write request.
5. **Review processing.** Under **Processing Status**, check which files are available. Use **Run Pipeline** to run the workflow again. It can reuse saved text, chunks, embeddings, answers, and records.

## How it works

DocuBrain-AI uses retrieval-augmented generation (RAG) to answer questions with evidence from matching text passages. A separate extraction step creates one structured record per claim for filtering, sorting, and reporting.

```mermaid
flowchart TD
    A[Claim PDFs] --> B[Extract text with PyMuPDF]
    B --> C[Combine and clean by claim ID]
    C --> D[Split into overlapping chunks]
    D --> E[OpenAI embeddings]
    E --> F[(ChromaDB)]
    F --> G[Document Q&A with sources]
    C --> H[Extract claim fields]
    H --> I[Validate with Pydantic and export CSV]
    I --> J[Claim records and quality reports]
    G --> K[Read-only agent]
    J --> K
```

### Where to find your results

| Path | Contents |
|---|---|
| [`data/raw/`](data/raw/) | Sample PDFs grouped by claim |
| `data/processed/` | Extracted text, cleaned claims, chunks, validation reports, and the local Chroma index |
| `data/output/claim_dataset.csv` | One row per extracted claim |
| `data/output/data_dictionary.csv` | Column types, descriptions, and examples |
| `data/output/data_quality_report.json` | Valid and invalid record counts and individual issues |
| `data/output/rag_answers.json` | Saved questions, answers, and source references |
| `data/output/agent_audit_trail.json` | Agent decisions, query plans, and errors |

## API

With FastAPI running, open **[interactive API docs](http://127.0.0.1:8001/docs)**. Choose an endpoint, click **Try it out**, enter the requested values, and click **Execute**.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | [`/health`](http://127.0.0.1:8001/health) | Check the backend |
| GET | [`/pipeline/status`](http://127.0.0.1:8001/pipeline/status) | Inspect generated files and the processing summary |
| POST | `/pipeline/run` | Run the full pipeline |
| GET | [`/claims`](http://127.0.0.1:8001/claims) | List claim records |
| GET | [`/claims/{claim_id}`](http://127.0.0.1:8001/claims/CLM2024002193) | Look up a claim |
| POST | `/rag/ask` | Ask a question about the documents |
| POST | `/agent/ask` | Send a request to the agent |
| GET | [`/audit-trail`](http://127.0.0.1:8001/audit-trail) | Review agent activity |

For a fresh document search, try this request body in **POST `/rag/ask`**. Setting `use_cache` to `false` bypasses saved answers.

```json
{
  "question": "What diagnosis is mentioned in the claim documents?",
  "top_k": 3,
  "use_cache": false
}
```

## Troubleshooting

| Symptom | What to do |
|---|---|
| Dashboard shows **Failed to fetch** | Open [the health endpoint](http://127.0.0.1:8001/health). Once it returns `ok`, confirm the API Base URL and click **Refresh**. |
| `claim_dataset.csv was not found` | Complete step 3 and check the terminal for skipped extraction or API errors. |
| `OPENAI_API_KEY is not set` | Check that `.env` sits beside `main.py` and contains a nonempty key. Restart FastAPI after editing it. |
| `No module named pip` | Run `.\.venv\Scripts\python.exe -m ensurepip --default-pip`, then repeat the dependency installation. |
| Existing answers appear after a rerun | The dashboard uses cached answers. Try the API example above to request a fresh answer from the current index. |

For implementation details, start with [the pipeline](main.py), [configuration](src/config/settings.py), [API routes](src/api/app.py), or [dashboard components](frontend/src/App.jsx).
