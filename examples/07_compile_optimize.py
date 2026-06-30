"""
Rung 7 — Compile / optimize the node  (stop hand-tuning prompts)

Define a typed signature + a metric + a few examples, and let DSPy COMPILE
the prompt (instructions + few-shot demos) for you against the metric.
This is the opposite of "prompt over and over": you optimize against a number.

Optional rung — needs DSPy:
    pip install dspy
    export OPENROUTER_API_KEY=sk-or-...
    python 07_compile_optimize.py

Note: DSPy uses LiteLLM, so the model id needs the `openrouter/` prefix
(different from the OpenAI-SDK examples, which use the bare slug).
"""
import os
import dspy

# LiteLLM-style id: openrouter/<provider>/<model>
MODEL = os.environ.get("DSPY_MODEL",
                       "openrouter/meta-llama/llama-3.3-70b-instruct:free")
dspy.configure(lm=dspy.LM(MODEL, api_key=os.environ["OPENROUTER_API_KEY"]))


class Triage(dspy.Signature):
    """Classify a support ticket's urgency."""
    ticket: str = dspy.InputField()
    urgency: str = dspy.OutputField(desc="one of: low, medium, high")


program = dspy.ChainOfThought(Triage)

trainset = [
    dspy.Example(ticket="Payments are down for all users!", urgency="high").with_inputs("ticket"),
    dspy.Example(ticket="Typo in the footer", urgency="low").with_inputs("ticket"),
    dspy.Example(ticket="Login is slow for some users", urgency="medium").with_inputs("ticket"),
    dspy.Example(ticket="Suspected data breach", urgency="high").with_inputs("ticket"),
]


def metric(example, pred, trace=None):
    return example.urgency.lower() == pred.urgency.lower()


# compile = search for the best prompt + few-shot demos against the metric
optimizer = dspy.BootstrapFewShot(metric=metric)
compiled = optimizer.compile(program, trainset=trainset)

print(compiled(ticket="The whole API is returning 500 errors").urgency)
