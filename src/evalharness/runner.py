import os

import requests

from .scoring import score


def echo_model(prompt):
    """Offline stand-in so the harness runs without an API key."""
    if "capital of France" in prompt:
        return "Paris"
    if "JSON" in prompt:
        return '{"name": "ada", "age": 36}'
    if "prime" in prompt:
        return "yes"
    return prompt[:50]


def call_model(prompt, model):
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        return echo_model(prompt)
    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
    resp = requests.post(
        f"{base}/chat/completions",
        headers={"Authorization": f"Bearer {key}"},
        json={"model": model, "messages": [{"role": "user", "content": prompt}]},
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


def run(cases, model, call=call_model):
    results = []
    for case in cases:
        output = call(case["prompt"], model)
        results.append(
            {
                "id": case["id"],
                "passed": score(case, output),
                "output": output,
            }
        )
    return results


def pass_rate(results):
    if not results:
        return 0.0
    return round(sum(r["passed"] for r in results) / len(results), 3)
