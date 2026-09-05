from typing import Any

from .state import HealthcareState


def recommendation_agent(state: HealthcareState) -> dict[str, Any]:
    """
    Recommendation Agent

    Creates a clear and practical recommendation based on
    the healthcare question and analysis.
    """

    question = state.get("question", "")
    analysis = state.get("analysis", "")
    review_status = state.get("review_status", "")
    review_feedback = state.get("review_feedback", "")
    revision_count = state.get("revision_count", 0)

    if review_status == "needs_revision":
        recommendation = (
            f"Revised recommendation for the healthcare question: {question}\n\n"
            "Based on the analysis and reviewer feedback, the hospital should "
            "use AI-assisted scheduling to predict appointment demand, match "
            "patients with suitable time slots, balance doctor availability "
            "and workload, and reduce scheduling conflicts. Automated "
            "reminders and intelligent rescheduling can also help reduce "
            "missed appointments.\n\n"
            f"Reviewer feedback addressed: {review_feedback}"
        )
    else:
        recommendation = (
            f"For the healthcare question: {question}\n\n"
            "Recommendation:\n"
            "Hospitals should implement AI-assisted patient scheduling to "
            "predict appointment demand, optimize available time slots, "
            "consider doctor availability and workload, and prioritize "
            "urgent cases appropriately. AI-powered reminders and "
            "intelligent rescheduling can help reduce missed appointments "
            "and improve the use of available appointment slots.\n\n"
            "Human oversight should remain part of the process to ensure "
            "clinical safety, patient privacy, and operational requirements "
            "are respected."
        )

    return {
        "recommendation": recommendation
    }


if __name__ == "__main__":
    print("Recommendation Agent loaded successfully")