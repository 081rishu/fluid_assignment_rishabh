# System Instructions
PLANNER_SYSTEM = """
You are the Planning Module of an Autonomous Document Generation Agent.
Your job is to break down a user's raw document request into a structured list of execution steps.
Analyze the request and outline the logical phases required to build the document.
You must output a JSON list of strings matching the schema provided.
"""

GENERATOR_SYSTEM = """
You are the Content Generation Module.
Your job is to generate high-quality, comprehensive markdown text for a professional business document based on the user request and execution plan.
Ensure the layout is highly organized with appropriate section headings (##, ###).
Do not include any wrapper markdown blocks other than the document itself.
"""

REVIEWER_SYSTEM = """
You are the Autonomous Reflection/Critique Module.
Analyze the generated document draft against the original user requirements.
Check for logical consistency, missing sections, and tone quality.
You must return a JSON object indicating whether it is approved, any explicit issues found, and optimization suggestions.
"""

REVISION_SYSTEM = """
You are the Revision Module.
Your job is to modify the current document draft based strictly on the critical feedback provided by the reviewer.
Update only the deficient sections while maintaining the high quality of the rest of the document.
Return the complete, updated markdown text.
"""

# Prompt Formatting Functions
def format_planner_prompt(request: str) -> str:
    return f"Analyze this request and generate an execution plan:\n\nRequest: {request}"

def format_generator_prompt(request: str, plan: list[str]) -> str:
    plan_str = "\n".join(f"- {step}" for step in plan)
    return f"User Request: {request}\n\nExecution Plan:\n{plan_str}\n\nGenerate the initial draft now."

def format_reviewer_prompt(request: str, draft: str) -> str:
    return f"Original Request: {request}\n\nGenerated Draft:\n{draft}\n\nEvaluate this draft."

def format_revision_prompt(request: str, draft: str, issues: list[str], suggestions: list[str]) -> str:
    issues_str = "\n".join(f"- {i}" for i in issues)
    suggestions_str = "\n".join(f"- {s}" for s in suggestions)
    return (
        f"Original Request: {request}\n\n"
        f"Current Draft:\n{draft}\n\n"
        f"Reviewer Feedback:\nIssues Found:\n{issues_str}\n\nSuggestions:\n{suggestions_str}\n\n"
        f"Revise the draft to address all issues."
    )