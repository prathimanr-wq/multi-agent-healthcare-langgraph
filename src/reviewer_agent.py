from typing import Any

from .state import HealthcareState


def reviewer_agent(state: HealthcareState) -> dict[str, Any]:
    """
    Reviewer Agent

    Reviews the recommendation and provides a review status
    and feedback.
    """

    recommendation = state.get("recommendation", "")

    if recommendation:
        review_status = "approved"
        review_feedback = "Recommendation reviewed successfully."

    else:
        review_status = "needs_revision"
        review_feedback = "Recommendation is missing."

    return {
        "review_status": review_status,
        "review_feedback": review_feedback
    }


if __name__ == "__main__":
    print("Reviewer Agent loaded successfully")