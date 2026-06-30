"""
Rung 2 — Composition  (small typed nodes, composed; functional + reuse)

Each node is a reusable function. A pipeline is just function composition.
Swap, reorder, or reuse nodes without touching the others.
"""
import os
from functools import reduce
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1",
                api_key=os.environ["OPENROUTER_API_KEY"])
MODEL = os.environ.get("MODEL", "openrouter/free")


def _ask(system: str, user: str) -> str:
    return client.chat.completions.create(model=MODEL, messages=[
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]).choices[0].message.content.strip()


# --- reusable nodes: each is a plain str -> str function ---
def translate_en(text): return _ask("Translate the text to English. Output only the translation.", text)
def summarize(text):    return _ask("Summarize the text in one sentence.", text)
def to_title(text):     return _ask("Rewrite the text as a punchy headline. Output only the headline.", text)


def pipe(*funcs):
    """Compose nodes left-to-right: pipe(f, g)(x) == g(f(x))."""
    return lambda x: reduce(lambda acc, f: f(acc), funcs, x)


if __name__ == "__main__":
    spanish = "La inteligencia artificial está cambiando la forma en que programamos."

    # one pipeline...
    print(pipe(translate_en, summarize)(spanish))
    # ...and the SAME nodes recombined into another
    print(pipe(translate_en, to_title)(spanish))
