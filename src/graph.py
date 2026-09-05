from .state import HealthcareState
from .research_agent import research_agent
from .analysis_agent import analysis_agent
from .recommendation_agent import recommendation_agent
from .reviewer_agent import reviewer_agent
from .revision_agent import revision_agent

from langgraph.graph import StateGraph, START, END
def create_final_report(state: HealthcareState) -> dict:
    """
    Create the final report from the completed workflow state.
    """

    final_report = (
    "========================================\n"
    "       AI HEALTHCARE ANALYSIS REPORT\n"
    "========================================\n\n"
    f"Healthcare Question:\n"
    f"{state.get('question', '')}\n\n"
    "----------------------------------------\n"
    "1. RESEARCH FINDINGS\n"
    "----------------------------------------\n"
    f"{state.get('research_findings', '')}\n\n"
    "----------------------------------------\n"
    "2. ANALYSIS\n"
    "----------------------------------------\n"
    f"{state.get('analysis', '')}\n\n"
    "----------------------------------------\n"
    "3. RECOMMENDATION\n"
    "----------------------------------------\n"
    f"{state.get('recommendation', '')}\n\n"
    "----------------------------------------\n"
    "4. REVIEW\n"
    "----------------------------------------\n"
    f"Status: {state.get('review_status', '')}\n"
    f"Feedback: {state.get('review_feedback', '')}\n"
    f"Revision Count: {state.get('revision_count', 0)}\n\n"
    "========================================\n"
    "             END OF REPORT\n"
    "========================================"
)

    return {
        "final_report": final_report
    }

def route_after_review(state: HealthcareState) -> str:
    """
    Decide what to do after the Reviewer Agent.

    Stop the revision loop after one revision attempt.
    """

    if state.get("review_status") == "approved":
        return "final_report"

    revision_count = state.get("revision_count", 0)

    if revision_count >= 1:
        return "final_report"

    return "revision"


# Create the graph using our shared healthcare state
builder = StateGraph(HealthcareState)

# Add the four agents as graph nodes
builder.add_node("research", research_agent)
builder.add_node("analysis", analysis_agent)
builder.add_node("recommendation", recommendation_agent)
builder.add_node("reviewer", reviewer_agent)
builder.add_node("revision", revision_agent)
builder.add_node("final_report", create_final_report)

# Connect the agents in sequence
builder.add_edge(START, "research")
builder.add_edge("research", "analysis")
builder.add_edge("analysis", "recommendation")
builder.add_edge("recommendation", "reviewer")
builder.add_conditional_edges(
    "reviewer",
    route_after_review,
    {
        "final_report": "final_report",
        "revision": "revision",
    },
)

builder.add_edge("revision", "reviewer")
builder.add_edge("final_report", END)

# Compile the graph
healthcare_graph = builder.compile()


if __name__ == "__main__":
    print("Healthcare LangGraph loaded successfully")