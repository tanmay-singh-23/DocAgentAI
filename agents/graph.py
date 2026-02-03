import sqlite3
from langgraph.graph import StateGraph
from langgraph.checkpoint.sqlite import SqliteSaver

from agents.state import AgentState
from agents.retrieval_agent import retrieval_agent
from agents.answer_agent import answer_agent
from agents.guardrail_agent import guardrail_agent


def build_agent_graph():

    print("\n[Graph] Initializing agent workflow")

    graph = StateGraph(AgentState)

    graph.add_node("retrieval", retrieval_agent)
    graph.add_node("answer", answer_agent)
    graph.add_node("guardrail", guardrail_agent)

    graph.set_entry_point("retrieval")
    graph.add_edge("retrieval", "answer")
    graph.add_edge("answer", "guardrail")
    graph.set_finish_point("guardrail")

    # Sql lite as persistent memory
    conn = sqlite3.connect("memory.db", check_same_thread=False)
    checkpointer = SqliteSaver(conn)

    return graph.compile(checkpointer=checkpointer)
