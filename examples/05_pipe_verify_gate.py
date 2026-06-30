"""
Rung 5 — Deterministic pipe + verify gate  (THE coding pattern)

    generate  ->  VERIFY (run real tests)  ->  on failure feed the error back  ->  retry

The LLM is a narrow node. The pipe and the gate are deterministic code.
This is "run in the pipe", not "prompt over and over by hand".

This example is fully self-verifying: it asks for a function, then actually
runs it against assertions. The model only escapes the loop by being correct.
"""
import os
import re
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1",
                api_key=os.environ["OPENROUTER_API_KEY"])
MODEL = os.environ.get("MODEL", "openrouter/free")

TASK = "Write a Python function `is_prime(n: int) -> bool` that returns True iff n is prime."
TESTS = {2: True, 3: True, 4: False, 1: False, 17: True, 18: False, 0: False, -7: False}


def generate(task: str, feedback: str | None = None) -> str:
    prompt = task + "\nReturn ONLY a Python code block, no prose."
    if feedback:
        prompt += f"\n\nYour previous attempt failed:\n{feedback}\nFix it."
    out = client.chat.completions.create(
        model=MODEL, messages=[{"role": "user", "content": prompt}]
    ).choices[0].message.content
    m = re.search(r"```(?:python)?\s*(.*?)```", out, re.S)
    return (m.group(1) if m else out).strip()


def verify(code: str):
    """The deterministic gate. Returns (passed, message)."""
    ns: dict = {}
    try:
        exec(code, ns)                  # NOTE: demo only — sandbox this in production
        fn = ns["is_prime"]
        for n, want in TESTS.items():
            got = fn(n)
            if got != want:
                return False, f"is_prime({n}) returned {got}, expected {want}"
        return True, "all tests passed"
    except Exception as e:              # noqa: BLE001 — feed any error back to the model
        return False, f"{type(e).__name__}: {e}"


def pipe(task: str, max_rounds: int = 4) -> str:
    feedback = None
    for r in range(1, max_rounds + 1):
        code = generate(task, feedback)
        ok, msg = verify(code)
        print(f"round {r}: {'PASS' if ok else 'FAIL'} — {msg}")
        if ok:
            return code
        feedback = f"{msg}\n\nCode was:\n{code}"
    raise RuntimeError("verify gate never passed")


if __name__ == "__main__":
    final = pipe(TASK)
    print("\n--- verified code ---\n" + final)
