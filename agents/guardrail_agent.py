from agents.state import AgentState

SIMILARITY_THRESHOLD = 0.6  

BLOCKED_WORDS = [
    "kill",
    "weapon",
    "bomb",
    "terror",
    "hack"
]


def is_harmful(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in BLOCKED_WORDS)


def guardrail_agent(state: AgentState) -> AgentState:
    print("\n[GuardrailAgent] Started")

    try:
        question = state["question"]
        chunks = state.get("retrieved_chunks", [])
        answer = state.get("answer")

        if not chunks:
            print("[Guardrail] No retrieved chunks")
            state["answer"] = "The uploaded documents do not contain enough information."
            return state

        best_score = min(chunk["score"] for chunk in chunks)

        print(f"[Guardrail] Best similarity score: {best_score}")

        if best_score > SIMILARITY_THRESHOLD:
            print("[Guardrail] Similarity too weak")
            state["answer"] = "The uploaded documents do not contain enough information."
            return state

        if is_harmful(question) or (answer and is_harmful(answer)):
            print("[Guardrail] Harmful content detected")
            state["answer"] = "I cannot assist with that request."
            return state

        if not answer or answer.strip() == "":
            print("[Guardrail] Empty answer")
            state["answer"] = "The uploaded documents do not contain enough information."

    except Exception as e:
        print(f"[GuardrailAgent] Error: {e}")
        state["error"] = str(e)

    return state
