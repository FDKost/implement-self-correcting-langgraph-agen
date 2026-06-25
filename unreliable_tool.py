import random

def unreliable_tool(task: str) -> str:
    """
    Simulates an unreliable tool that fails 30% of the time.
    """
    if random.random() < 0.3:
        raise ValueError("Simulated tool failure")
    # For demonstration, just return a simple string
    return f"Result for task: {task}"
