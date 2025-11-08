from textwrap import dedent
from typing import Optional


def build_prompt(task_description: str, complexity: str, stack: Optional[str]) -> str:
    stack_line = f"Stack context: {stack}." if stack else ""
    template = f"""\
    Estimate how long a mid-level developer would take to complete this task.

    Requirements:
    - Provide a realistic range such as "3-4 hours" or "2-3 days".
    - Consider complexity tag: {complexity}.
    - {stack_line}
    - Output JSON with keys: estimate_range, confidence, summary, assumptions.
    - Keep sentences short and practical for project planning.

    Task description:
    {task_description}
    """
    return dedent(template)
