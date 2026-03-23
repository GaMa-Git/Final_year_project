from llm import call_llm
def repair(code, reflection_json):
    prompt = f"""
    Fix the Python code.

    Root Cause:
    {reflection_json["root_cause"]}

    Fix Strategy:
    {reflection_json["fix_strategy"]}

    Code:
    {code}

    STRICT RULES:
    - ONLY return raw Python code
    - NO explanation
    - NO markdown
    - NO comments outside code
    - Do NOT write anything except code
    """

    return call_llm(prompt)