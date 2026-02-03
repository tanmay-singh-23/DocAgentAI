from agents.state import AgentState
from utils.answer_generator import generate_answer
from langchain_core.messages import HumanMessage, AIMessage


def answer_agent(state: AgentState) -> AgentState:
    print("\n[AnswerAgent] Started")

    try:
        question = state["question"]
        chunks = state["retrieved_chunks"]

        history = state.get("chat_history", [])

        texts = [c["text"] for c in chunks]

        # Convert message objects to readable string
        history_text = "\n".join(
            f"{type(m).__name__}: {m.content}" for m in history
        )

        answer = generate_answer(
            question=question,
            retrieved_chunks=texts,
            chat_history=history_text
        )

        # Append new messages to chat history
        updated_history = history + [
            HumanMessage(content=question),
            AIMessage(content=answer)
        ]

        state["chat_history"] = updated_history
        state["answer"] = answer

    except Exception as e:
        print(f"[AnswerAgent] Error: {e}")
        state["error"] = str(e)

    return state
