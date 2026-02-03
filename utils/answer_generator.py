from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# Initialize Gemini chat model
_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    temperature=0
)


def generate_answer(question: str, retrieved_chunks: list[str], chat_history: str) -> str:
    """
    Generate answer strictly from provided document chunks.
    """

    if not retrieved_chunks:
        return "The uploaded documents do not contain enough information."

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are a document question answering assistant.

Previous conversation:
{chat_history}

Use ONLY the information from the context below.
If the answer is not present in the context, say:
"The uploaded documents do not contain enough information."

Context:
{context}

Question:
{question}

Answer:
"""

    response = _llm.invoke(prompt)

    return response.content.strip()
