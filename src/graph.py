from typing import TypedDict
from langgraph.graph import StateGraph, END

from src.agents import planner_agent, executor_agent, writer_agent, critic_agent

class AgentState(TypedDict):
    topic: str
    queries: list[str]
    notes: str
    report: str
    approved: bool
    feedback: str
    attempts: int

def planner_node(state: AgentState) -> AgentState:
    print("Planner: research plan bana raha hai...")
    queries = planner_agent(state["topic"])
    return {**state, "queries": queries}

def executor_node(state: AgentState) -> AgentState:
    print("Executor: web par search kar raha hai...")
    notes = executor_agent(state["queries"])
    return {**state, "notes": notes}

def writer_node(state: AgentState) -> AgentState:
    print(f"Writer: report likh raha hai, attempt {state['attempts'] + 1}...")
    report = writer_agent(state["topic"], state["notes"], state["feedback"])
    return {**state, "report": report, "attempts": state["attempts"] + 1}

def critic_node(state: AgentState) -> AgentState:
    print("Critic: report check kar raha hai...")
    approved, feedback = critic_agent(state["topic"], state["notes"], state["report"])
    print(f"Critic ka faisla: {'APPROVED' if approved else 'REJECTED'} - {feedback}")
    return {**state, "approved": approved, "feedback": feedback}

def should_continue(state: AgentState) -> str:
    if state["approved"]:
        return "end"
    if state["attempts"] >= 2:
        return "end"
    return "rewrite"

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_node)
    graph.add_node("executor", executor_node)
    graph.add_node("writer", writer_node)
    graph.add_node("critic", critic_node)

    graph.set_entry_point("planner")
    graph.add_edge("planner", "executor")
    graph.add_edge("executor", "writer")
    graph.add_edge("writer", "critic")

    graph.add_conditional_edges(
        "critic",
        should_continue,
        {"rewrite": "writer", "end": END},
    )

    return graph.compile()

def run_automind(topic: str) -> AgentState:
    app = build_graph()
    initial_state = {
        "topic": topic,
        "queries": [],
        "notes": "",
        "report": "",
        "approved": False,
        "feedback": "",
        "attempts": 0,
    }
    return app.invoke(initial_state)