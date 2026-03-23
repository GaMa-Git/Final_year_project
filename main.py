from agents.generator import generate_code
from execution.sandbox import execute_code
from agents.reflection import reflect
from agents.repair import repair
from agents.evaluator import evaluate
from llm import clean_code
from utils import extract_json

print("🔥 Script started")


# ✅ Custom validator
def custom_validator(task, output):
    task = task.lower()
    output = output.lower()

    if "cycle" in task:
        return "CORRECT" if "true" in output else "INCORRECT"

    return "UNKNOWN"


# ✅ Edge case checker
def edge_case_check(code, task):
    code = code.lower()
    task = task.lower()

    if "divide" in task:
        return "0" in code

    if "list" in task or "array" in task:
        return "len" in code or "if not" in code

    if "string" in task:
        return "[::-1]" in code or "reversed" in code

    return True


# ✅ Robust evaluation (fixed)
def robust_evaluation(task, code, output, result):
    if not result["success"]:
        return "INCORRECT"

    if output.strip() == "":
        return "INCORRECT"

    # Only trust LLM when needed
    llm_eval = evaluate(task, code, output).strip()
    return "CORRECT" if llm_eval == "CORRECT" else "INCORRECT"


def run(task):
    # 🔥 STEP 1: generate raw + debug
    raw_code = generate_code(task)
    print("\n🔍 RAW LLM OUTPUT:\n", raw_code)

    code = clean_code(raw_code)

    # 🔥 FIX: fallback if empty
    if not code.strip():
        print("⚠️ Cleaned code empty, using raw output")
        code = raw_code

    print("\n🧾 Generated Code:\n", code)

    for i in range(3):
        print(f"\n--- Attempt {i+1} ---")

        # 🔥 ALWAYS clean before execution
        code = clean_code(code)

        if not code.strip():
            print("⚠️ Code became empty before execution, regenerating...")
            code = clean_code(generate_code(task))

        result = execute_code(code)
        output = result.get("output", "")

        print("📤 Output:", output)

        # ✅ Evaluation
        custom_eval = custom_validator(task, output)

        if custom_eval != "UNKNOWN":
            evaluation = custom_eval
        else:
            evaluation = robust_evaluation(task, code, output, result)

        print("🧪 Evaluation:", evaluation)

        # ✅ SUCCESS CASE
        if evaluation == "CORRECT":

            if edge_case_check(code, task):
                print("✅ Final Robust Code Achieved")
                print("\n🚀 FINAL BEST CODE:\n")
                print(code)
                return
            else:
                print("⚠️ Edge cases not handled")
                failure_reason = f"Code does not handle edge cases properly for task: {task}"

        else:
            if not result["success"]:
                failure_reason = result["error"]
                print("❌ Runtime Error:", failure_reason)
            else:
                failure_reason = f"Incorrect output for task: {task}. Output: {output}"
                print("❌ Logical Error Detected")

        # ✅ Reflection
        raw_reflection = reflect(task, code, failure_reason)
        print("🧠 Reflection:\n", raw_reflection)

        reflection_json = extract_json(raw_reflection)

        if "root_cause" not in reflection_json:
            reflection_json = {
                "root_cause": "unknown issue",
                "fix_strategy": "rewrite correct code with proper logic"
            }

        # ✅ Repair
        new_code = repair(code, reflection_json)
        new_code = clean_code(new_code)

        # 🔥 FIX: prevent empty repair
        if not new_code.strip():
            print("⚠️ Repair returned empty, regenerating...")
            new_code = clean_code(generate_code(task))

        print("🔧 Repaired Code:\n", new_code)

        code = new_code

    print("\n⚠️ Failed after retries")
    print("\n🚀 BEST ATTEMPTED CODE:\n")
    print(code)


if __name__ == "__main__":
    task = input("Enter task: ")
    run(task)