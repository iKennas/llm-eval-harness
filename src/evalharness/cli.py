import argparse
import json
import sys

from .report import regressions, to_markdown
from .runner import pass_rate, run


def main(argv=None):
    p = argparse.ArgumentParser(prog="eval")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run")
    r.add_argument("cases")
    r.add_argument("--model", default="gpt-4o-mini")
    r.add_argument("--baseline")
    r.add_argument("--save")
    args = p.parse_args(argv)

    cases = json.load(open(args.cases, encoding="utf-8"))
    results = run(cases, args.model)

    print(to_markdown(results, args.model))
    print(f"\npass rate: {pass_rate(results)}")

    if args.save:
        json.dump(results, open(args.save, "w", encoding="utf-8"), indent=2)

    if args.baseline:
        base = json.load(open(args.baseline, encoding="utf-8"))
        regs = regressions(base, results)
        if regs:
            print(f"\nREGRESSIONS: {', '.join(regs)}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
