from llm import call_llm

def generate_test_cases(task):
    prompt = f"""
    Generate 2 test cases for this task with expected outputs.

    Task:
    {task}

    Return in format:
    input → expected_output
    """

    return call_llm(prompt)