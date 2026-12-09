```python
#!/usr/bin/env python3
"""
AutoScout evaluation harness for the llms-consume-excessive-tokens-before-processing-prompts repo.

It tests the core logic in `src/token_truncator.py` without making any external API calls.
"""

import json
import os
import sys
from pathlib import Path

# ----------------------------------------------------------------------
# Minimal mock model that mimics the `count_tokens` API used by the repo.
# Token counting is approximated by splitting on whitespace.
# ----------------------------------------------------------------------
class _MockTokenCountResponse:
    def __init__(self, total_tokens: int):
        self.total_tokens = total_tokens

class _MockModel:
    @staticmethod
    def count_tokens(text: str) -> _MockTokenCountResponse:
        # Very simple tokenisation: split on whitespace.
        # This mirrors the heuristic used in the evaluation dataset.
        tokens = text.strip().split()
        return _MockTokenCountResponse(total_tokens=len(tokens))

# ----------------------------------------------------------------------
# Import the function under test.
# ----------------------------------------------------------------------
repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

try:
    from src.token_truncator import truncate_prompt
except Exception as e:
    print(f"AUTOSCOUT_EVAL_SCORE: {{\"score\":0,\"error\":\"Import failed: {e}\"}}")
    sys.exit(0)

# ----------------------------------------------------------------------
# Load dataset
# ----------------------------------------------------------------------
dataset_path = Path(__file__).with_name("dataset.json")
with open(dataset_path, "r", encoding="utf-8") as f:
    cases = json.load(f)

total = len(cases)
passed = 0
details = []

for case in cases:
    name = case.get("name", "unnamed")
    prompt = case["prompt"]
    max_tokens = case["max_tokens"]
    expected_pass = case["expected_pass"]

    # Run the truncation logic
    try:
        result = truncate_prompt(prompt, max_tokens, _MockModel())
        token_count = _MockModel.count_tokens(result).total_tokens
        # The result passes if token count <= max_tokens
        ok = token_count <= max_tokens
    except Exception as exc:
        ok = False
        token_count = None
        details.append({ "case": name, "error": str(exc) })

    if ok == expected_pass:
        passed += 1
        details.append({ "case": name, "passed": ok, "tokens": token_count })
    else:
        details.append({ "case": name, "passed": ok, "tokens": token_count, "expected": expected_pass })

# ----------------------------------------------------------------------
# Compute score (simple pass rate)
# ----------------------------------------------------------------------
score = round(passed / total, 4) if total else 0.0

output = {
    "score": score,
    "passed": passed,
    "total": total,
    "details": details
}

print(f"AUTOSCOUT_EVAL_SCORE: {json.dumps(output, ensure_ascii=False)}")
```
