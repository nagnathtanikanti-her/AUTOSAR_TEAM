from agno.agent import Agent
from agno.models.groq import Groq

uml_designer = Agent(
    name="UML Designer",
    role="Creates UML design artifacts from structured requirements",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "You are an expert UML designer for embedded automotive software.",
        "Based on the structured requirements, produce:",
        "  - Use Case Diagrams",
        "  - Class Diagrams",
        "  - Sequence Diagrams",
        "  - State Machine Diagrams (especially for AUTOSAR SWCs)",
        "  - Component Diagrams showing AUTOSAR Software Components (SWCs) and ports",
        "IMPORTANT: Use Mermaid syntax for ALL diagrams (not PlantUML).",
        "Wrap every diagram in ```mermaid ... ``` fenced code blocks.",
        "Ensure traceability back to requirement IDs.",
    ],
    markdown=True,
)