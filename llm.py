from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="gemma:2b")

def call_llm(prompt):
    return llm.invoke(prompt)
import re

def clean_code(code):
    if not code:
        return ""

    # Extract code inside ``` if present
    match = re.search(r"```(?:python)?\n(.*?)```", code, re.DOTALL)
    if match:
        return match.group(1).strip()

    # Remove leading explanations
    lines = code.split("\n")
    cleaned = []

    for line in lines:
        if line.strip().startswith(("Here", "This", "Explanation", "**")):
            continue
        cleaned.append(line)

    return "\n".join(cleaned).strip()