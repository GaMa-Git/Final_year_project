from llm import call_llm

def reflect(task, code, error):
    prompt = f"""
    You are a senior Python engineer debugging code.

    Task:
    {task}

    Code:
    {code}

    Problem:
    {error}

    Analyze deeply and return STRICT JSON:

    {{
      "root_cause": "...specific mistake...",
      "fix_strategy": "...clear steps to fix logic..."
    }}

    Rules:
    - Be precise
    - Mention algorithm mistake
    - Mention edge cases
    - No explanation outside JSON
    """

    return call_llm(prompt)