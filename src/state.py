from typing import TypedDict


class HealthcareState(TypedDict):
    question: str
    research_findings: str
    analysis: str
    recommendation: str
    review_status: str
    review_feedback: str
    revision_count: int
    final_report: str