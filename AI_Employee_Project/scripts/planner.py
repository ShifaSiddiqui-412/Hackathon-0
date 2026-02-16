"""
Planner Module
Generates task plans from task descriptions.
"""

from datetime import datetime


def create_plan(task_name, task_content):
    """
    Create a structured plan from a task description.

    Args:
        task_name: Name of the task
        task_content: Content/description of the task

    Returns:
        Formatted plan as markdown string
    """

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Parse task content to extract key information
    lines = task_content.strip().split('\n')

    # Build the plan
    plan = f"""# Plan: {task_name}

**Created:** {timestamp}
**Status:** Pending Approval

---

## Original Task

{task_content}

---

## Analysis

### Task Type
- [ ] Research
- [ ] Development
- [ ] Documentation
- [ ] Bug Fix
- [ ] Feature Request

### Complexity
- [ ] Simple (< 1 hour)
- [ ] Medium (1-4 hours)
- [ ] Complex (> 4 hours)

---

## Execution Plan

### Step 1: Preparation
- Review requirements
- Gather necessary resources
- Identify dependencies

### Step 2: Implementation
- Execute main task
- Follow best practices
- Document progress

### Step 3: Verification
- Test results
- Quality check
- Document outcomes

---

## Resources Needed

- [ ] Documentation
- [ ] Tools
- [ ] External data

---

## Expected Outcomes

1. Task completed successfully
2. Documentation updated
3. Results verified

---

## Notes

*Add any additional notes or considerations here.*

---

**Next Action:** Review and approve this plan to move forward.
"""

    return plan


def analyze_task_complexity(task_content):
    """Analyze task complexity based on content."""
    word_count = len(task_content.split())

    if word_count < 50:
        return "Simple"
    elif word_count < 200:
        return "Medium"
    else:
        return "Complex"
