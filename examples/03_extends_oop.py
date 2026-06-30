"""
Rung 3 — Extends / OOP  (a base Agent, specialized by subclassing)

A base class holds the shared machinery (model, call). Subclasses extend it:
override the system prompt, or override run() to add pre/post-processing.
Reuse by inheritance.
"""
import os
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1",
                api_key=os.environ["OPENROUTER_API_KEY"])
MODEL = os.environ.get("MODEL", "openrouter/free")


class Agent:
    """Shared machinery. Subclasses just declare a `system` prompt."""
    system = "You are a helpful assistant."

    def run(self, user: str) -> str:
        return client.chat.completions.create(model=MODEL, messages=[
            {"role": "system", "content": self.system},
            {"role": "user", "content": user},
        ]).choices[0].message.content.strip()


class Summarizer(Agent):
    system = "Summarize the user's text in 3 bullet points."


class Shouter(Agent):                      # override run() to post-process
    system = "Reply in one short sentence."

    def run(self, user: str) -> str:
        return super().run(user).upper()   # reuse parent, then transform


if __name__ == "__main__":
    print(Summarizer().run(
        "DSPy compiles prompts. LangGraph runs deterministic graphs. "
        "Agent Spec declares agents as data."))
    print(Shouter().run("Tell me a fun fact about prime numbers."))
