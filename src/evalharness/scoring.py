import json
import re


def exact(output, expected):
    return output.strip() == (expected or "").strip()


def contains(output, expected):
    return (expected or "").lower() in output.lower()


def regex(output, expected):
    return re.search(expected or "", output.strip()) is not None


def json_valid(output, expected=None):
    text = output.strip()
    # tolerate models that wrap JSON in a ```json fence
    fence = re.search(r"```(?:json)?\s*(.+?)```", text, re.S)
    if fence:
        text = fence.group(1).strip()
    try:
        json.loads(text)
        return True
    except ValueError:
        return False


SCORERS = {
    "exact": exact,
    "contains": contains,
    "regex": regex,
    "json_valid": json_valid,
}


def score(case, output):
    fn = SCORERS.get(case["scorer"])
    if fn is None:
        raise ValueError(f"unknown scorer: {case['scorer']}")
    return bool(fn(output, case.get("expected")))
