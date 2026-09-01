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
        f"Healthcare Question:\n{state.get('question', '')}\n\n"
        f"Research Findings:\n{state.get('research_findings', '')}\n\n"
        f"Analysis:\n{state.get('analysis', '')}\n\n"
        f"Recommendation:\n{state.get('recommendation', '')}\n\n"
        f"Review Status:\n{state.get('review_status', '')}\n\n"
        f"Review Feedback:\n{state.get('review_feedback', '')}"
    )

    return {
        "final_report": final_report
    }

def route_after_review(state: HealthcareState) -> str:
    """
    Decide what to do after the Reviewer Agent.
    """

    if state.get("review_status") == "approved":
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