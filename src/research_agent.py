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
        f"For the healthcare question: {question}\n\n"
        "Key research findings:\n"
        "1. AI can analyze appointment demand, patient priorities, "
        "doctor availability, and available time slots to support better scheduling.\n"
        "2. Predictive models can help hospitals anticipate high-demand periods "
        "and reduce scheduling conflicts and unused appointment slots.\n"
        "3. AI-assisted scheduling can prioritize urgent cases while considering "
        "doctor workload, department capacity, and patient preferences.\n"
        "4. Automated reminders and intelligent rescheduling can help reduce "
        "missed appointments and improve utilization of available slots.\n"
        "5. Human oversight is important because scheduling decisions in healthcare "
        "must consider clinical urgency, safety, privacy, and operational constraints."
    )

    return {
        "research_findings": research_findings
    }


if __name__ == "__main__":
    print("Research Agent loaded successfully")