from llm import call_llm

def evaluate(task, code, output):
    prompt = f"""
    You are a STRICT evaluator.

    Task:
    {task}

    Code:
    {code}

    Output:
    {output}

    Rules:
    - Return ONLY one word
    - CORRECT or INCORRECT
    - No explanation
    - No code
    """

    response = call_llm(prompt).strip().upper()

    # 🔥 HARD FILTER (CRITICAL)
    if response == "CORRECT":
        return "CORRECT"
    else:
        return "INCORRECT"