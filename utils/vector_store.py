from pathlib import Path
import uuid
import chromadb
from chromadb.config import Settings
from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from dotenv import load_dotenv

load_dotenv()

# Initialize embedding model
# _embeddings = OpenAIEmbeddings(
#     model="text-embedding-3-small",
# )

_embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")


BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_DB_PATH = BASE_DIR / "vector_db"


def get_chroma_client():
    return chromadb.PersistentClient(
        path=str(VECTOR_DB_PATH)
    )


def get_collection(client, name: str = "documents"):
    """
    Create or fetch collection
    """
    return client.get_or_create_collection(name)

def embed_and_store(chunks: list[dict], collection):

    texts = [chunk["text"] for chunk in chunks]
    pages = [chunk["page"] for chunk in chunks]

    embeddings = _embeddings.embed_documents(texts)

    ids = [str(uuid.uuid4()) for _ in texts]

    metadatas = [{"page": page} for page in pages]

    collection.add(
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )

    return len(texts)

def semantic_search(collection, query: str, top_k: int = 5):

    query_embedding = _embeddings.embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "distances", "metadatas"]
    )

    documents = results["documents"][0]
    distances = results["distances"][0]
    metadatas = results["metadatas"][0]

    data = []

    for doc, score, meta in zip(documents, distances, metadatas):
        data.append({
            "text": doc,
            "score": score,
            "page": meta["page"]
        })

    return data