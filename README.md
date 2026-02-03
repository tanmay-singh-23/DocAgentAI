# 📄 DocAgentAI

🚀 **DocAgentAI** is a multi-agent AI backend system for document-grounded question answering, built using modern GenAI technologies such as FastAPI, LangGraph, and Retrieval-Augmented Generation (RAG). It enables users to upload documents and interact with them conversationally while ensuring answers are strictly derived from the provided content with transparent references.

The system is designed to be scalable, safe, and extensible — making it suitable for real-world AI applications.

---

## ✨ Key Features

- 📂 Upload and process PDF documents  
- 📖 Automated text extraction with page-level metadata  
- 🔍 Intelligent text chunking for efficient retrieval  
- 🧠 Semantic search using vector embeddings (ChromaDB)  
- 🤖 Multi-agent orchestration using LangGraph  
- 💬 Persistent session-based chat memory (SQLite checkpointing)  
- 🛡 Guardrails to prevent hallucinations and unsafe responses  
- 📑 Source references with page numbers for every answer  

---

## 🏗️ System Architecture Overview

```

User
│
▼
FastAPI Backend
│
├── Document Upload & Ingestion
│     ├── PDF Text Extraction
│     ├── Chunking
│     └── Vector Embedding (Gemini)
│
├── ChromaDB (Vector Store)
│
└── LangGraph Agent Workflow
├── Retrieval Agent
├── Answer Generation Agent
└── Guardrail Agent
├── Relevance Control
├── Similarity Threshold
└── Safety Filtering
↓
Persistent Memory (SQLite Checkpoint)

```

---

## 🧠 Agent Workflow

### 🔍 Retrieval Agent
- Performs semantic search over embedded document chunks  
- Fetches the most relevant content for the query  

### ✍️ Answer Agent
- Uses retrieved chunks as context  
- Generates grounded responses using LLMs  
- Incorporates session memory for conversational continuity  

### 🛡 Guardrail Agent
- Ensures answers are relevant to the document  
- Applies similarity score thresholds  
- Blocks harmful or unsafe content  
- Prevents hallucinated responses  

---

## 📁 Project Structure

```

docagent-ai/
│
├── main.py
├── upload/
│
├── agents/
│   ├── graph.py
│   ├── state.py
│   ├── retrieval_agent.py
│   ├── answer_agent.py
│   └── guardrail_agent.py
│
├── utils/
│   ├── pdf_reader.py
│   ├── text_chunker.py
│   ├── vector_store.py
│   └── answer_generator.py
│
├── vector_db/
├── agent_memory.db
├── .env
└── README.md

````

---

## ⚙️ Tech Stack

| Layer | Technology |
|------|-----------|
Backend API | FastAPI  
Agent Orchestration | LangGraph  
LLM Provider | Google Gemini  
Embeddings | Gemini Embedding API  
Vector Database | ChromaDB  
Persistence | SQLite (LangGraph checkpointing)  
Environment Management | uv + python-dotenv  

---

## 🚀 Setup & Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/docagent-ai.git
cd docagent-ai
````

---

### 2️⃣ Create virtual environment (uv)

```bash
uv venv
uv activate
```

---

### 3️⃣ Install dependencies

```bash
uv sync
```

---

### 4️⃣ Setup environment variables

Create `.env` file:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

---

### 5️⃣ Run the server

```bash
uv run uvicorn main:app --reload
```

---

## 📤 API Endpoints

### 📂 Upload Document

```
POST /upload
```

Upload a PDF file for ingestion.

---

### ❓ Query Document

```
POST /query
```

**Parameters:**

* `question` → User query
* `session_id` (optional) → Conversation session

If no session_id is provided, a new one is automatically generated.

---

### 📥 Example Response

```json
{
  "session_id": "abc123",
  "question": "What is the document about?",
  "answer": "The document discusses...",
  "references": [1, 3],
  "supporting_chunks": [
    {
      "page": 1,
      "text": "This section explains...",
      "score": 0.5946040153503418
    }
  ]
}
```

---

## 🛡 Safety & Guardrails

DocAgentAI implements multiple safety mechanisms:

* Similarity-based relevance filtering
* Hallucination prevention when context is insufficient
* Harmful content detection
* Strict document-grounded answering

If sufficient information is not found, the system responds clearly instead of guessing.

---

## 💬 Persistent Memory

The platform uses **LangGraph checkpointing with SQLite** to maintain session-based conversational memory, allowing:

* Follow-up questions
* Context-aware responses
* Long-running conversations

Each session is uniquely identified using a session ID.

---

## 🌱 Future Enhancements (Planned)

* 🔧 Tool calling for dynamic actions
* 📚 Multi-document support
* 🔎 Hybrid search (vector + keyword)
* 🤖 LLM-based answer evaluation agent
* 🔐 PII detection and redaction
* 📊 Confidence scoring

---

## 🎯 Use Cases

* Document Q&A systems
* Knowledge assistants
* Research analysis tools
* Customer support automation
* Internal company knowledge bots

---

## 🏆 Why DocAgentAI?

* Built with modern agent frameworks
* Scalable backend architecture
* Production-style safety controls
* Transparent, explainable answers
* Designed for extensibility

---

---

## 👤 Author

**Tanmay Singh**  
GenAI & Backend Engineer  

- 🎓 Electrical & Electronics Engineering (VNIT Nagpur)  
- 💼 Experience in building scalable AI systems and agentic workflows  
- 🔗 Passionate about Generative AI, RAG systems, and backend architecture  



