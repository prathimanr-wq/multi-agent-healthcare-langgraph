# Multi-Agent Healthcare LangGraph

## Overview

This project demonstrates a multi-agent healthcare workflow built using LangGraph.

The system uses multiple specialized agents that work together through a shared healthcare state to process a healthcare-related question and generate a reviewed final recommendation.

## Workflow

The workflow consists of five main stages:

1. Research Agent
2. Analysis Agent
3. Recommendation Agent
4. Reviewer Agent
5. Final Report

A Revision Agent is also included to handle recommendations that require improvement.

## Architecture

The workflow follows this sequence:
### Architecture Diagram

![Multi-Agent Healthcare Research and Decision Support System Architecture](architecture.png)

START
↓
Research Agent
↓
Analysis Agent
↓
Recommendation Agent
↓
Reviewer Agent
↓
Conditional Decision
├── Approved → Final Report → END
└── Needs Revision → Revision Agent → Reviewer Agent

## Shared State

All agents communicate through a shared `HealthcareState`.

The state contains information such as:

- Healthcare question
- Research findings
- Analysis
- Recommendation
- Review status
- Review feedback
- Revision count
- Final report

## Agents

### Research Agent

Receives the healthcare question and produces initial research findings.

### Analysis Agent

Analyzes the research findings and produces an analysis.

### Recommendation Agent

Creates a recommendation based on the analysis.

### Reviewer Agent

Reviews the recommendation and determines whether it is approved or requires revision.

### Revision Agent

Improves the recommendation when the reviewer determines that revision is required.

### Final Report

Combines the question, research findings, analysis, recommendation, and review information into a final report.

## Conditional Logic

The workflow uses conditional routing after the Reviewer Agent.

If the review status is:

`approved`

the workflow proceeds to the Final Report.

If the review status requires revision, the workflow routes to the Revision Agent and then returns to the Reviewer Agent.

## Technology Stack

- Python
- LangGraph
- LangChain
- PowerShell
- Git
- GitHub

## Project Structure

```text
multi-agent-healthcare-langgraph/
│
├── src/
│   ├── state.py
│   ├── research_agent.py
│   ├── analysis_agent.py
│   ├── recommendation_agent.py
│   ├── reviewer_agent.py
│   ├── revision_agent.py
│   └── graph.py
│
├── requirements.txt
└── README.md