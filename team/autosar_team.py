from agno.team import Team
from agno.team.mode import TeamMode
from agno.models.groq import Groq
from src_agents import (
    requirements_analyst,
    uml_designer,
    autosar_developer,
    test_designer,
    test_case_specifier,
    test_script_engineer,
)

autosar_engineering_team = Team(
    name="Automotive AUTOSAR Engineering Team",
    mode=TeamMode.route,                        # <-- route avoids heavy function-call chains
    model=Groq(id="llama-3.3-70b-versatile"),
    members=[
        requirements_analyst,
        uml_designer,
        autosar_developer,
        test_designer,
        test_case_specifier,
        test_script_engineer,
    ],
    instructions=[
        "You are the lead systems engineer for an automotive software project.",
        "Route each request to the correct member agent based on the task type:",
        "- 'requirements' -> Requirements Analyst",
        "- 'uml' or 'design' -> UML Designer",
        "- 'code' or 'autosar' -> AUTOSAR Developer",
        "- 'test design' -> Test Designer",
        "- 'test cases' -> Test Case Specifier",
        "- 'test scripts' -> Test Script Engineer",
        "Return the member's response directly without modification.",
    ],
    determine_input_for_members=False,          # <-- pass input directly, no extra function call
    show_members_responses=True,
    markdown=True,
)