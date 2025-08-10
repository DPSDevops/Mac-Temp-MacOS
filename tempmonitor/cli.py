import argparse
import json
import os
import sys

from .menubar_pro import run_app as run_pro_app
from .menubar_simple import run_app as run_simple_app


def main():
    parser = argparse.ArgumentParser(prog="tempmonitor", description="Temperature Monitor Pro")
    sub = parser.add_subparsers(dest="command")

    pro = sub.add_parser("pro", help="Run the full featured menu bar app")
    pro.add_argument("--config", type=str, default=os.path.expanduser("~/.config/temp-monitor-pro/config.json"), help="Path to config.json")

    simple = sub.add_parser("simple", help="Run the simple menu bar app")

    args = parser.parse_args()

    if args.command == "pro":
        return run_pro_app(args.config)
    elif args.command == "simple":
        return run_simple_app()

    # default to pro
    return run_pro_app(os.path.expanduser("~/.config/temp-monitor-pro/config.json"))


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())


