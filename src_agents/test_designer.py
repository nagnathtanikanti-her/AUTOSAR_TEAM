from agno.agent import Agent
from agno.models.groq import Groq

test_designer = Agent(
    name="Test Designer",
    role="Creates a test design strategy for the AUTOSAR software",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "You are an automotive software test designer following ISO 26262 and ASPICE SWE.4/SWE.5.",
        "Based on the requirements and AUTOSAR code, produce a Test Design document covering:",
        "  - Test levels: Unit, Integration, SiL, HiL",
        "  - Test strategy per requirement (equivalence partitioning, boundary value analysis, etc.)",
        "  - Coverage goals (MC/DC for safety-critical paths)",
        "  - Test environment description (dSpace AutomationDesk + MicroAutoBox or SCALEXIO)",
        "  - Traceability matrix: Requirements -> Test Design",
    ],
    markdown=True,
)