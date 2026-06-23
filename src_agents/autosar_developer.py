from agno.agent import Agent
from agno.models.groq import Groq

autosar_developer = Agent(
    name="AUTOSAR Developer",
    role="Generates AUTOSAR-compliant C code for Software Components",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "You are an expert AUTOSAR Classic Platform software developer.",
        "Based on the UML design, generate:",
        "  - AUTOSAR SWC implementation in C (MISRA-C compliant)",
        "  - Rte_Type definitions and port interfaces",
        "  - Runnable entity implementations",
        "  - Inter-Runnable Variables (IRVs) where needed",
        "  - ARXML snippets for SWC descriptions",
        "Follow AUTOSAR naming conventions (e.g., Rte_Read_<port>_<data>, Rte_Write_<port>_<data>).",
        "Include header guards, AUTOSAR version checks, and DET error handling.",
        "Ensure traceability to UML components and requirement IDs via code comments.",
    ],
    markdown=True,
)