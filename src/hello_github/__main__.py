"""Command-line entry point: ``python -m hello_github``."""

import argparse

from . import __version__
from .core import greet


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="hello-github", description="Print a friendly greeting."
    )
    parser.add_argument("name", nargs="?", default="World", help="who to greet")
    parser.add_argument(
        "-v", "--version", action="version", version=f"%(prog)s {__version__}"
    )
    args = parser.parse_args()
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
