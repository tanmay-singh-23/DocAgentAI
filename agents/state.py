from typing import Dict, TypedDict, List, Optional
from langchain_core.messages import BaseMessage


class AgentState(TypedDict):
    question: str
    retrieved_chunks: Optional[List[str]]
    answer: Optional[str]
    error: Optional[str]
    chat_history: Optional[List[BaseMessage]]
