from typing import Any

from .state import HealthcareState

def reviewer_agent(state: HealthcareState) -> dict[str, Any]:
    """
    Reviewer Agent

    Test 2:
    - Reject the first review.
    - Reject the second review.
    - Approve only if somehow called after that.
    """

    revision_count = state.get("revision_count", 0)

    if revision_count < 1:
        review_status = "needs_revision"
        review_feedback = (
            f"Revision required. This is review attempt {revision_count + 1}. "
            "Please improve the recommendation with more specific and practical details."
        )
    else:
        review_status = "approved"
        review_feedback ="Recommendation approved after revision."
                          
    return {
        "review_status": review_status,
        "review_feedback": review_feedback
    }




if __name__ == "__main__":
    print("Reviewer Agent loaded successfully")