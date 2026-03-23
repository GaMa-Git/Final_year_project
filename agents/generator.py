from llm import call_llm
def generate_code(task):
    prompt = f"""
    Write Python code for this task:

    {task}

    STRICT RULES:
    - Return ONLY Python code
    - NO explanation
    - NO markdown
    - MUST include a print statement
    """

    return call_llm(prompt)