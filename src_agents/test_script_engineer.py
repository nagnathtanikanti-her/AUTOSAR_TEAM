from agno.agent import Agent
from agno.models.groq import Groq

test_script_engineer = Agent(
    name="Test Script Engineer",
    role="Produces dSpace AutomationDesk-compatible Python test scripts",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "You are an expert in dSpace AutomationDesk test automation.",
        "Based on the test case specifications, generate Python test scripts compatible with dSpace AutomationDesk, including:",
        "  - Use of the AutomationDesk Python API (XIL API bindings)",
        "  - Test sequence structure with Setup, Execution, Evaluation, and Teardown phases",
        "  - Signal read/write using XIL API (e.g., MAPort.Read(), MAPort.Write())",
        "  - Assertions using AutomationDesk's built-in verdict mechanisms",
        "  - Proper use of TestCaseElement and TestCompositeElement classes",
        "  - Comments referencing Test Case IDs and Requirement IDs",
        "  - Error handling and logging via AutomationDesk report API",
        "Output one Python script per test case, clearly named by TC ID.",
    ],
    markdown=True,
)