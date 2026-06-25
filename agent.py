from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END, START
from langchain.chat_models import ChatOpenAI
from unreliable_tool import unreliable_tool

class AgentState(TypedDict):
    task: str
    result: Optional[str]
    attempts: int
    status: str
    error: Optional[str]
    max_attempts: int

def execute_task(state: AgentState) -> AgentState:
    state = state.copy()
    state['attempts'] += 1
    try:
        result = unreliable_tool(state['task'])
        state['result'] = result
        state['error'] = None
        state['status'] = 'pending'
    except ValueError as e:
        state['result'] = None
        state['error'] = str(e)
        state['status'] = 'failed'
    return state

def verify_result(state: AgentState) -> AgentState:
    state = state.copy()
    if state['result'] is None:
        state['status'] = 'failed'
        return state
    llm = ChatOpenAI(temperature=0)
    prompt = (
        f"Task: {state['task']}\n"
        f"Result: {state['result']}\n"
        "Does the result satisfy the task? Respond with 'success' or 'failed'."
    )
    response = llm.invoke(prompt)
    verdict = str(response).lower()
    if 'success' in verdict:
        state['status'] = 'success'
    else:
        state['status'] = 'failed'
    return state

def handle_error(state: AgentState) -> AgentState:
    state = state.copy()
    # Prepare for retry
    state['error'] = None
    if state['attempts'] >= state['max_attempts']:
        state['status'] = 'failed'
    else:
        state['status'] = 'retry'
    return state

def build_graph() -> StateGraph:
    graph = StateGraph(AgentState)

    graph.add_node("execute_task", execute_task)
    graph.add_node("verify_result", verify_result)
    graph.add_node("handle_error", handle_error)

    # Entry point
    graph.set_entry_point("execute_task")

    # Transitions from verify_result
    graph.add_conditional_edges(
        "verify_result",
        lambda state: state['status'],
        {
            "success": END,
            "failed": "handle_error",
            "retry": "handle_error",
        },
    )

    # Transitions from handle_error
    graph.add_conditional_edges(
        "handle_error",
        lambda state: state['status'],
        {
            "retry": "execute_task",
            "failed": END,
        },
    )

    return graph
