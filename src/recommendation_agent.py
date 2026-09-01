from typing import Any

from .state import HealthcareState


def recommendation_agent(state: HealthcareState) -> dict[str, Any]:
    """
    Recommendation Agent

    Takes the analysis from the shared state
    and produces a healthcare recommendation.
    """

    analysis = state.get("analysis", "")

    recommendation = (
        f"Recommendation based on the analysis: {analysis}"
    )

    return {
        "recommendation": recommendation
    }


if __name__ == "__main__":
    print("Recommendation Agent loaded successfully")