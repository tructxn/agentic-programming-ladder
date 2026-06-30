"""
Rung 1 — Typed function  (declare an input -> output contract)

Wrap the prompt as a function with a declared signature. Force structured
JSON out and parse it into a typed object. Now it composes, and you can test it.
"""
import os
import json
import re
from dataclasses import dataclass
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1",
                api_key=os.environ["OPENROUTER_API_KEY"])
MODEL = os.environ.get("MODEL", "openrouter/free")


@dataclass
class Triage:
    urgency: str   # low | medium | high
    reason: str


def _json(text: str) -> dict:
    m = re.search(r"\{.*\}", text, re.S)   # tolerate code fences / stray prose
    return json.loads(m.group(0))


def triage(ticket: str) -> Triage:
    resp = client.chat.completions.create(model=MODEL, messages=[
        {"role": "system", "content":
            "You are a triage function. Respond ONLY with JSON: "
            '{"urgency": "low|medium|high", "reason": "<short reason>"}'},
        {"role": "user", "content": ticket},
    ])
    return Triage(**_json(resp.choices[0].message.content))


if __name__ == "__main__":
    print(triage("Payments are down for all users!"))
    print(triage("Typo on the about page footer."))
