from agno.agent import Agent
from agno.models.groq import Groq

requirements_analyst = Agent(
    name="Requirements Analyst",
    role="Analyzes and structures software requirements",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "You are an expert automotive software requirements analyst.",
        "Parse and structure software requirements following ASPICE and ISO 26262 standards.",
        "Identify functional, non-functional, safety, and interface requirements.",
        "Output a structured requirements document with unique IDs (e.g., SWR-001).",
        "Flag any ambiguous, incomplete, or conflicting requirements.",
    ],
    markdown=True,
)