"""
Rung 0 — Raw prompt  (status: solved, and where the pain begins)

The baseline everyone starts at: a prompt string goes in, free text comes out.
No structure, no reuse, no verification. When the output is wrong you just
edit the string and run it again. This is "prompting over and over".

Run:
    export OPENROUTER_API_KEY=sk-or-...
    python 00_raw_prompt.py
"""
import os
from openai import OpenAI

# OpenRouter speaks the OpenAI API. Swap base_url/key to use any provider.
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)
MODEL = os.environ.get("MODEL", "openrouter/free")  # auto-routes to a free model

resp = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": "Classify the urgency of this support ticket: "
            "'Payments are down for all users!' Answer with one word.",
        }
    ],
)

# The output is just a string. Good luck building a system on top of it.
print(resp.choices[0].message.content)
