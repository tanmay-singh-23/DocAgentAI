import uuid
from fastapi import FastAPI, UploadFile
from pathlib import Path
import os
import shutil
from utils.pdf_reader import extract_text_with_pages
from utils.text_chunk import chunk_pages
from utils.answer_generator import generate_answer
from utils.vector_store import (
    get_chroma_client,
    get_collection,
    embed_and_store
)
from agents.graph import build_agent_graph

app = FastAPI()

UPLOAD_DIR = Path(__file__).parent / "upload"

os.makedirs(UPLOAD_DIR, exist_ok=True)

# Init vector DB once
chroma_client = get_chroma_client()
collection = get_collection(chroma_client)

# Build agent graph
agent_graph = build_agent_graph()

@app.get('/')
def root():
    return {"message": "GenAI Backend Running..."}

@app.post("/upload")
def upload_file(file: UploadFile):

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    print("\n[Upload] File saved")

    existing_data = collection.get()

    if existing_data and existing_data.get("ids"):
        print(f"[Upload] Clearing {len(existing_data['ids'])} old embeddings")
        collection.delete(ids=existing_data["ids"])
    else:
        print("[Upload] No previous embeddings found")

    # Extract text with page numbers
    pages = extract_text_with_pages(str(file_path))
    print(f"[Upload] Extracted {len(pages)} pages")

    # Create chunks
    chunks = chunk_pages(pages)
    print(f"[Upload] Created {len(chunks)} chunks")

    # Store embeddings + metadata
    stored = embed_and_store(chunks, collection)

    print(f"[Upload] Stored {stored} embeddings")

    return {
        "status": "success",
        "file": file.filename,
        "pages": len(pages),
        "chunks": len(chunks),
        "stored": stored
    }

@app.post("/query")
def query_docs(question: str, session_id: str | None = None):

    print("\n=== New Query Request ===")
    
    if not session_id:
        session_id = str(uuid.uuid4())
        print(f"[Session] Created new session: {session_id}")
    else:
        print(f"[Session] Using session: {session_id}")

    initial_state = {
        "question": question,
        "chat_history": [],
        "retrieved_chunks": None,
        "answer": None,
        "error": None
    }

    # Invoke agent graph
    final_state = agent_graph.invoke(
        initial_state,
        config={"configurable": {"thread_id": session_id}}
    )

    if final_state.get("error"):
        return {
            "session_id": session_id,
            "question": question,
            "error": final_state["error"]
        }

    references = list({
        chunk["page"]
        for chunk in final_state["retrieved_chunks"]
    })

    supporting_chunks = [
        {
            "page": chunk["page"],
            "text": chunk["text"],
            "score": chunk["score"]
        }
        for chunk in final_state["retrieved_chunks"]
    ]

    return {
        "session_id": session_id,
        "question": question,
        "answer": final_state["answer"],
        "references": sorted(references),
        "supporting_chunks": supporting_chunks
    }
