"""
Rung 4 — Declarative spec  (declare the agent, don't code it)

Agents live in agents.yaml as DATA. A tiny generic runtime loads the spec
and runs any agent by name. Add an agent = edit YAML, write zero new code.
This is the seed of Open Agent Spec / Agent Definition Language.
"""
import os
import yaml
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1",
                api_key=os.environ["OPENROUTER_API_KEY"])
MODEL = os.environ.get("MODEL", "openrouter/free")

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = yaml.safe_load(open(os.path.join(HERE, "agents.yaml")))


def run_agent(name: str, user_input: str) -> str:
    spec = SPEC["agents"][name]                    # <- the declaration
    resp = client.chat.completions.create(model=MODEL, messages=[
        {"role": "system", "content": spec["system"]},
        {"role": "user", "content": user_input},
    ])
    return resp.choices[0].message.content.strip()


if __name__ == "__main__":
    text = ("Ada Lovelace met Charles Babbage in 1833 to discuss "
            "the Analytical Engine.")
    for name in SPEC["agents"]:                     # the runtime is generic
        print(f"\n[{name}]\n{run_agent(name, text)}")
