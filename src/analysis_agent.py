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
    f"Analysis of the research findings:\n\n"
    "The findings indicate that AI can improve hospital patient scheduling "
    "by matching patient demand with doctor availability and hospital capacity.\n\n"
    "Key analysis:\n"
    "1. Predicting appointment demand can help hospitals prepare for busy periods.\n"
    "2. Intelligent scheduling can reduce conflicts and unused appointment slots.\n"
    "3. AI can help prioritize urgent cases while considering operational constraints.\n"
    "4. Automated reminders and rescheduling can improve appointment utilization.\n"
    "5. AI should support healthcare staff rather than replace human clinical judgment."
)

    return {
        "analysis": analysis
    }


if __name__ == "__main__":
    print("Analysis Agent loaded successfully")