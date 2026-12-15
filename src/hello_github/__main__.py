"""Command-line entry point: ``python -m hello_github``."""

import argparse

from . import __version__
from .core import greet


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="hello-github", description="Print a greeting, or serve the web app."
    )
    parser.add_argument("name", nargs="?", default="World", help="who to greet")
    parser.add_argument(
        "-v", "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument("--serve", action="store_true", help="run the web server")
    parser.add_argument("--host", default="127.0.0.1", help="bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="bind port (default: 8000)")
    args = parser.parse_args()

    # `hello-github serve` is a friendly alias for `--serve`
    if args.serve or args.name == "serve":
        try:
            import uvicorn
        except ImportError:
            parser.error(
                "web dependencies not installed; run: pip install -e '.[web]'"
            )
        uvicorn.run("hello_github.api.app:app", host=args.host, port=args.port)
        return 0

    print(greet(args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
