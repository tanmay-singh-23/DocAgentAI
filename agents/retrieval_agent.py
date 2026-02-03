from agents.state import AgentState
from utils.vector_store import get_chroma_client, semantic_search, get_collection

chroma_client = get_chroma_client()
collection = get_collection(chroma_client)


def retrieval_agent(state: AgentState) -> AgentState:
    print("\n[RetrievalAgent] Started")

    try:
        question = state["question"]

        results = semantic_search(collection, question)

        state["retrieved_chunks"] = results

        print(f"[RetrievalAgent] Retrieved {len(results)} chunks")

    except Exception as e:
        print(f"[RetrievalAgent] Error: {e}")
        state["error"] = str(e)
        state["retrieved_chunks"] = []

    return state
