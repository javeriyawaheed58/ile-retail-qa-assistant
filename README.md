# 🛒 Île Retail AI Assistant
> An Enterprise-Grade Voice & Text RAG Policy Assistant for Île Retail Group (France)

![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688)
![React](https://img.shields.io/badge/React-18-61DAFB)
![LangChain](https://img.shields.io/badge/LangChain-LCEL-green)
![Meta Llama 3.1](https://img.shields.io/badge/LLM-Meta%20Llama%203.1-violet)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED)

---

## 📌 Executive Overview

The **Île Retail AI Assistant** is an internal knowledge agent built for retail store employees of Île Retail Group across France. Instead of calling regional headquarters or scrolling through lengthy manuals, store staff can ask complex policy questions via **Voice** or **Text** and receive instant, grounded responses backed by real internal policy documents.

### 🧠 Core Functionality
* **Grounded Policy Question Answering**: Uses Retrieval-Augmented Generation (RAG) to ensure responses are strictly based on internal documentation.
* **Dual-Mode Voice & Text Support**: Real-time Web Speech API integration for speech recognition and natural voice synthesis.
* **Source Attribution & Transparency**: Displays exact document titles, sections, and text excerpts for every generated answer.
* **Live Real-Time Analytics**: Admin dashboard tracking total queries, average response latency, voice usage ratios, and trending policy topics.
* **Enterprise Interface**: Fully responsive, locked viewport UI designed in alignment with modern AI workspaces like Notion AI and ChatGPT Enterprise.

---

## 📂 Knowledge Base Coverage

The RAG pipeline indexes and queries three core operational policy documents:
1. **Returns & Refunds Policy (`ORG-POL-RET-001`)**: 30-day windows, damaged stock rules, no-receipt workflows, and manager override conditions.
2. **Promotional & Loyalty Programme Policy (`ORG-POL-LOY-014`)**: Île Rewards tiers, point multipliers, promo code stacking, and staff discounts.
3. **Store Operations & Security Policy (`ORG-POL-SEC-003`)**: Loss prevention protocols, opening/closing checklists, fraud checks (>€200), and emergency escalation.

---

## 🏗️ System Architecture

[ Store Staff / User ]
│
├─── (Voice / Text Query)
▼
[ React + Vite Frontend ] ──(HTTP POST)──► [ FastAPI Backend Router ]
│
├─► [ Vector Search: ChromaDB ]
│    └─ Embedding: BAAI/bge-small-en-v1.5
│
└─► [ LLM Chain: LangChain / Groq ]
└─ Model: Meta Llama 3.1 8B Instant
│
▼
[ Structured JSON Response ]
│
┌────────┴────────┐
▼                 ▼
[ Chat Stream ]   [ Live Analytics ]
---

## 🛠️ Tech Stack

* **Frontend**: React 18, Tailwind CSS, Web Speech API, Lucide Icons.
* **Backend Framework**: FastAPI, Uvicorn, Pydantic.
* **Orchestration & RAG**: LangChain (LCEL), Groq API (`llama-3.1-8b-instant`).
* **Embeddings & Vector Database**: `FastEmbedEmbeddings` (`BAAI/bge-small-en-v1.5`), ChromaDB.
* **Containerization**: Docker, Docker Compose.

---

## 🚀 Quick Start & Deployment

### Prerequisites
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
* Groq API Key set in environment variables.

### Installation Steps

1. **Clone Repository**:
   ```bash
   git clone [https://github.com/your-username/ile-retail-qa-assistant.git](https://github.com/your-username/ile-retail-qa-assistant.git)
   cd ile-retail-qa-assistant

Environment Configuration:
Create a .env file in the project root:

Code snippet

GROQ_API_KEY=your_groq_api_key_here
MODEL_NAME=llama-3.1-8b-instant
CHROMA_PERSIST_DIR=./data/processed_chunks


Run with Docker Compose:
Bashdocker compose up --build -d


Access Applications:

Frontend UI: http://localhost:5173FastAPI
Swagger Docs: http://localhost:8000/docs📑

API Endpoints Summary   

Method             Endpoint                                    Description
POST            /api/v1/query        Submits a voice/text question and returns answer with document citations.
GET             /api/v1/analytics    Returns real-time metrics (query counts, latency, topic distribution).

---

### 🛡️ 2. `.gitignore` File Configuration

GitHub par sensitive API keys (`.env`) aur heavy folders (`node_modules`, `__pycache__`) push hone se bachane ke liye **`.gitignore`** file zaroori hai.

Root folder mein **`.gitignore`** file banayein (agar pehle se nahi hai) aur usme yeh text daal dein:

```gitignore
# Environment Variables
.env
.env.local

# Python
__pycache__/
*.py[cod]
*$py.class
.venv/
venv/
ENV/

# Node / React
node_modules/
frontend/node_modules/
dist/
build/

# Vector DB & Storage
data/processed_chunks/
data/chroma/
*.sqlite3

# IDE & OS
.vscode/
.idea/
.DS_Store