def regressions(baseline, current):
    """Cases that passed in baseline but fail now, keyed by id."""
    base = {r["id"]: r["passed"] for r in baseline}
    out = []
    for r in current:
        if base.get(r["id"]) and not r["passed"]:
            out.append(r["id"])
    return out


def to_markdown(results, model):
    lines = [f"## {model}", "", "| case | result |", "|------|--------|"]
    for r in results:
        mark = "pass" if r["passed"] else "FAIL"
        lines.append(f"| {r['id']} | {mark} |")
    return "\n".join(lines)
