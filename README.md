# llm-eval-harness

Run a suite of prompts against one or more models, score the outputs, and diff
the results against a saved baseline so you can catch regressions when you swap
a model or tweak a system prompt.

Test cases are just JSON. Each case picks a scorer — exact match, substring,
regex, or "is it valid JSON" — and the runner produces a table plus a pass-rate
per model.

## Quick start

```bash
pip install -e .
eval run examples/cases.json --model gpt-4o-mini --baseline baseline.json
```

Without an API key the runner uses an echo model so you can see the plumbing
work end to end.

## Test case format

```json
[
  {
    "id": "capital-fr",
    "prompt": "What is the capital of France? One word.",
    "scorer": "contains",
    "expected": "Paris"
  }
]
```

Scorers: `exact`, `contains`, `regex`, `json_valid`.

## Regressions

`eval run ... --baseline baseline.json` flags any case that passed in the
baseline but fails now, and exits non-zero — drop it in CI to gate a model bump.

## License

MIT
