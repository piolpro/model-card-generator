import argparse
import sys
from .core import load_json, render_model_card


def main(argv=None):
    parser = argparse.ArgumentParser(prog="model-card-generator")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build")
    build.add_argument("reports", nargs="+")
    build.add_argument("--model", required=True)
    build.add_argument("--output")
    args = parser.parse_args(argv)
    reports = [load_json(path) for path in args.reports]
    text = render_model_card(args.model, reports, args.reports)
    if args.output:
        open(args.output, "w", encoding="utf-8").write(text)
    else:
        print(text)
    return 0

if __name__ == "__main__":
    sys.exit(main())
