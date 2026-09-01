from typing import Any

from .state import HealthcareState


def research_agent(state: HealthcareState) -> dict[str, Any]:
    """
    Research Agent

    Takes the healthcare question from the shared state
    and produces research findings.
    """

    question = state.get("question", "")

    research_findings = (
        f"Initial research completed for the healthcare question: {question}"
    )

    return {
        "research_findings": research_findings
    }


if __name__ == "__main__":
    print("Research Agent loaded successfully")