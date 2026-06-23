from dotenv import load_dotenv
load_dotenv()

import os
from src_agents import (
    requirements_analyst,
    uml_designer,
    autosar_developer,
    test_designer,
    test_case_specifier,
    test_script_engineer,
)

# ---------------------------------------------------------------------------
# Output directory
# ---------------------------------------------------------------------------
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Raw requirements input
# ---------------------------------------------------------------------------
RAW_REQUIREMENTS = """
# - The system shall monitor vehicle speed via a CAN signal
#   (VehicleSpeed, 0-255 km/h, 10ms cycle).
# - The system shall activate an overspeed warning output
#   (OverspeedWarning, Boolean) when speed exceeds 120 km/h.
# - The warning shall deactivate when speed drops below 115 km/h (hysteresis).
# - The system shall debounce the warning activation by 500ms.
If temperature [[S_TAcqn_HalfBrdgT1_degC]]
is greater than T_HalfBrdgT_UpprLim
for T_FDTI_HalfBrdgT,
the software shall trigger [MajorReaction] immediately.

Additional Information:
S_TAcqn_HalfBrdgT1_degC ha min value -40degC and max value 150 DegC
T_HalfBrdgT_UpprLim is 110
And Where min = 1000ms and max = 1000ms for T_FDTI_HalfBrdg
- Safety classification: ASIL-B.
"""

# ---------------------------------------------------------------------------
# Helper: save output to file silently
# ---------------------------------------------------------------------------
def save(filename: str, content: str, header: str):
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# {header}\n\n")
        f.write(content)
    print(f"[OK] Saved: {filepath}")   # single-line status only


# ---------------------------------------------------------------------------
# Pipeline — each agent runs silently, output saved to file
# ---------------------------------------------------------------------------
def run_pipeline():

    # STEP 1 — Requirements Analysis -> .md
    print("[1/6] Running Requirements Analyst...")
    req_response = requirements_analyst.run(
        f"Analyze and structure these requirements:\n{RAW_REQUIREMENTS}",
        stream=False,
    )
    req_output = req_response.content
    save(
        "01_requirements.md",
        req_output,
        "Software Requirements Analysis (ASPICE / ISO 26262)",
    )

    # STEP 2 — UML Design -> .md (PlantUML blocks inside)
    print("[2/6] Running UML Designer...")
    uml_response = uml_designer.run(
        f"Create UML diagrams based on these structured requirements:\n{req_output}",
        stream=False,
    )
    uml_output = uml_response.content
    save(
        "02_uml_design.md",
        uml_output,
        "UML Design Artifacts (PlantUML)",
    )

    # STEP 3 — AUTOSAR C Code -> .md (fenced C code blocks inside)
    print("[3/6] Running AUTOSAR Developer...")
    code_response = autosar_developer.run(
        f"Generate AUTOSAR C code based on this UML design:\n{uml_output}",
        stream=False,
    )
    code_output = code_response.content
    save(
        "03_autosar_code.md",
        code_output,
        "AUTOSAR Classic SWC Implementation (MISRA-C / ARXML)",
    )

    # STEP 4 — Test Design -> .md
    print("[4/6] Running Test Designer...")
    test_design_response = test_designer.run(
        f"Create a test design based on:\n"
        f"REQUIREMENTS:\n{req_output}\n\n"
        f"AUTOSAR CODE:\n{code_output}",
        stream=False,
    )
    test_design_output = test_design_response.content
    save(
        "04_test_design.md",
        test_design_output,
        "Test Design Document (ISO 26262 / ASPICE SWE.4-SWE.5)",
    )

    # # STEP 5 — Test Case Specifications -> .yaml
    # print("[5/6] Running Test Case Specifier...")
    # tc_response = test_case_specifier.run(
    #     f"Write detailed test case specifications based on this test design:\n{test_design_output}",
    #     stream=False,
    # )
    # tc_output = tc_response.content

    # # Strip markdown fences if the model wraps YAML in ```yaml ... ```
    # yaml_content = tc_output
    # if "```yaml" in yaml_content:
    #     yaml_content = yaml_content.split("```yaml", 1)[-1].rsplit("```", 1)[0].strip()
    # elif "```" in yaml_content:
    #     yaml_content = yaml_content.split("```", 1)[-1].rsplit("```", 1)[0].strip()

    # save(
    #     "05_test_cases.yaml",
    #     yaml_content,
    #     "",   # no header for pure YAML
    # )
    # # Rewrite without the markdown header for valid YAML
    # with open(os.path.join(OUTPUT_DIR, "05_test_cases.yaml"), "w", encoding="utf-8") as f:
    #     f.write(yaml_content)
    # print(f"[OK] Saved: {os.path.join(OUTPUT_DIR, '05_test_cases.yaml')} (YAML cleaned)")

# STEP 5 — Test Case Specifications -> .md (Markdown tables + Mermaid)
    print("[5/6] Running Test Case Specifier...")
    tc_response = test_case_specifier.run(
        f"Write detailed test case specifications based on this test design:\n{test_design_output}",
        stream=False,
    )
    tc_output = tc_response.content
    save(
        "05_test_cases.md",
        tc_output,
        "Test Case Specifications (ISO 26262 / ASPICE SWE.4)",
    )

    # STEP 6 — dSpace AutomationDesk Test Scripts -> .py
    print("[6/6] Running Test Script Engineer...")
    script_response = test_script_engineer.run(
        f"Generate dSpace AutomationDesk Python test scripts for these test cases:\n{tc_output}",
        stream=False,
    )
    script_output = script_response.content

    # Strip markdown fences if the model wraps Python in ```python ... ```
    py_content = script_output
    if "```python" in py_content:
        py_content = py_content.split("```python", 1)[-1].rsplit("```", 1)[0].strip()
    elif "```" in py_content:
        py_content = py_content.split("```", 1)[-1].rsplit("```", 1)[0].strip()

    with open(os.path.join(OUTPUT_DIR, "06_test_scripts.py"), "w", encoding="utf-8") as f:
        f.write(py_content)
    print(f"[OK] Saved: {os.path.join(OUTPUT_DIR, '06_test_scripts.py')} (Python cleaned)")

    print("\n[DONE] All artifacts saved to the 'output/' folder.")


if __name__ == "__main__":
    run_pipeline()