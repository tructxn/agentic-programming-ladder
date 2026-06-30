# From Prompting to Programming — The Agent Abstraction Ladder

> Stop prompting over and over. **Declare** agents as composable programs and **run them inside a deterministic pipe** — calling the model narrowly at typed nodes, routing requests through a capability gateway.

This is a single-page essay (`index.html`) + a folder of **runnable** Python examples — one per rung of the ladder. It traces the climb from a raw prompt string to a declarative, verifiable, self-optimizing agent system.

The content follows a real line of questioning: *what would it look like if agent declaration were as programmatic and systematic as software — declare, compose, extend, reuse, route via a gateway, and run in a pipe instead of re-prompting?*

## The ladder

| Rung | Concept | File | Status |
|------|---------|------|--------|
| 0 | Raw prompt | `examples/00_raw_prompt.py` | ✓ solved (and the pain) |
| 1 | Typed function (declare I/O) | `examples/01_typed_function.py` | ✓ solved |
| 2 | Composition (functional, reuse) | `examples/02_composition.py` | ✓ solved |
| 3 | Extends / OOP | `examples/03_extends_oop.py` | ◐ proto |
| 4 | Declarative spec (agent as data) | `examples/04_declarative_spec.py` + `agents.yaml` | ◎ emerging |
| 5 | **Deterministic pipe + verify gate** | `examples/05_pipe_verify_gate.py` | ✓ the winning coding pattern |
| 6 | Capability gateway (API gateway for agents) | `examples/06_capability_gateway.py` | ◐ proto |
| 7 | Compile / optimize the node (DSPy) | `examples/07_compile_optimize.py` | ◎ emerging |

Open `index.html` in a browser (or publish it via GitHub Pages) for the full write-up.

## Run the examples — for free

The examples call models through **OpenRouter** (an OpenAI-compatible gateway) and default to its **free** models, so you can run everything at no cost.

1. Get a free key at <https://openrouter.ai/keys>.
2. Install deps and set the key:

```bash
pip install -r examples/requirements.txt
export OPENROUTER_API_KEY=sk-or-...
```

3. Run any rung:

```bash
cd examples
python 00_raw_prompt.py
python 05_pipe_verify_gate.py     # fully self-verifying — runs real tests in a loop
```

### Choosing a model

Free model IDs churn. The examples default to `MODEL=openrouter/free`, which auto-routes among whatever is free. To pin a specific one, browse <https://openrouter.ai/models?max_price=0> and override:

```bash
export MODEL="meta-llama/llama-3.3-70b-instruct:free"
```

- **Rungs 0–6** use the OpenAI SDK → use the bare OpenRouter slug (`openrouter/free`, `meta-llama/...:free`).
- **Rung 7** uses DSPy/LiteLLM → needs the `openrouter/` prefix (set via `DSPY_MODEL`).
- Want Claude/GPT instead? Just set `MODEL` to that slug (it won't be free).

### Notes
- Free tier limits are ~20 requests/min, ~200/day — the examples stay light.
- Rung 5 executes model-generated code with `exec()` for the demo. **Sandbox this in production.**
- Verified: all files pass `python -m py_compile`; the rung-5 verify gate is exercised offline in both pass and fail cases. Live model calls require your `OPENROUTER_API_KEY`.
