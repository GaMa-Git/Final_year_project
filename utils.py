import json
import re

def extract_json(text):
    try:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except:
        pass

    return {
        "root_cause": "unknown",
        "fix_strategy": "rewrite code correctly"
    }