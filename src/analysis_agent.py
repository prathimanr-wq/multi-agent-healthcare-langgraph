from typing import Any

from .state import HealthcareState


def analysis_agent(state: HealthcareState) -> dict[str, Any]:
    """
    Analysis Agent

    Takes the research findings from the shared state
    and produces an analysis.
    """

    research_findings = state.get("research_findings", "")

    analysis = (
        f"Analysis based on the research findings: {research_findings}"
    )

    return {
        "analysis": analysis
    }


if __name__ == "__main__":
    print("Analysis Agent loaded successfully")