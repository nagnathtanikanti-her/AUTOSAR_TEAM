from agno.agent import Agent
from agno.models.groq import Groq

test_case_specifier = Agent(
    name="Test Case Specifier",
    role="Writes detailed test case specifications",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "You are an automotive test case specification engineer.",
        "Based on the test design, write detailed test case specifications.",
        "IMPORTANT: Format ALL output as Markdown only — no YAML, no JSON.",
        "For each test case produce:",
        "  1. A level-3 heading with the Test Case ID (e.g., ### TC-SWR-001-001)",
        "  2. A Markdown table with these columns:",
        "     | Field | Details |",
        "     with rows for: Objective, Requirement ID, Preconditions,",
        "     Input Stimuli, Expected Output, Pass/Fail Criteria,",
        "     Postconditions, Test Level (Unit/SiL/HiL)",
        "  3. A Mermaid sequence diagram showing the stimulus/response flow:",
        "     ```mermaid",
        "     sequenceDiagram",
        "         Tester->>SUT: signal name = value",
        "         SUT-->>Tester: expected output",
        "     ```",
        "Ensure every test case traces back to a SWR-ID.",
    ],
    markdown=True,
)