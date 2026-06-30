"""
Rung 6 — Capability gateway  (an API gateway, but for agents)

Agents publish capabilities. A router matches a generic natural-language
request to the best agent and dispatches it. Routing by MEANING, not URL path.

    request --> [router: match capability] --> chosen agent --> answer
"""
import os
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1",
                api_key=os.environ["OPENROUTER_API_KEY"])
MODEL = os.environ.get("MODEL", "openrouter/free")

# --- registry: each agent declares what it can do (its "capability card") ---
REGISTRY = {
    "billing": {"can": "refunds, invoices, payment failures, charges, billing",
                "system": "You are the billing agent. Help with payments, refunds, invoices."},
    "tech":    {"can": "bugs, errors, crashes, login problems, app not working",
                "system": "You are technical support. Help debug product issues."},
    "sales":   {"can": "pricing, plans, upgrades, discounts, new purchases",
                "system": "You are the sales agent. Help with plans, pricing and upgrades."},
}


def route(request: str) -> str:
    cards = "\n".join(f"- {name}: {a['can']}" for name, a in REGISTRY.items())
    out = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content":
        f"Agents:\n{cards}\n\nRequest: {request!r}\n"
        "Reply with ONLY the single best agent name."}]).choices[0].message.content
    for name in REGISTRY:                       # robust to extra words in the reply
        if name in out.lower():
            return name
    return "tech"                               # fallback


def dispatch(request: str):
    name = route(request)
    a = REGISTRY[name]
    answer = client.chat.completions.create(model=MODEL, messages=[
        {"role": "system", "content": a["system"]},
        {"role": "user", "content": request},
    ]).choices[0].message.content.strip()
    return name, answer


if __name__ == "__main__":
    for req in ["I was charged twice this month!",
                "The app crashes when I click login",
                "Can I upgrade to the team plan?"]:
        name, answer = dispatch(req)
        print(f"\n[routed -> {name}]  {req}\n{answer[:200]}")
