from typing import Any

from .state import HealthcareState


def revision_agent(state: HealthcareState) -> dict[str, Any]:
    """
    Revision Agent

    Improves the recommendation when the Reviewer
    determines that a revision is required.
    """

    recommendation = state.get("recommendation", "")
    review_feedback = state.get("review_feedback", "")
    revision_count = state.get("revision_count", 0)

    revised_recommendation = (
        f"Revised recommendation based on reviewer feedback: "
        f"{review_feedback}. Original recommendation: {recommendation}"
    )

    return {
        "recommendation": revised_recommendation,
        "revision_count": revision_count + 1
    }


if __name__ == "__main__":
    print("Revision Agent loaded successfully")