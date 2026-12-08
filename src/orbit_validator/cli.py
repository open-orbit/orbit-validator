"""Console entry point for validation and inspection."""

import argparse
import json
import sys
from importlib.metadata import version
from pathlib import Path

from .conformance import diagnostic, inspect_exchange, validate


def main():
    parser = argparse.ArgumentParser(prog="orbit-validator")
    parser.add_argument("--version", action="version", version=version("open-orbit-validator"))
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "inspect"):
        command = commands.add_parser(name)
        command.add_argument("file", help="UTF-8 JSON file, or - for standard input")
    options = parser.parse_args()
    try:
        content = sys.stdin.buffer.read() if options.file == "-" else Path(options.file).read_bytes()
        document, errors = validate(content)
    except OSError as error:
        document = None
        errors = [diagnostic("input.unreadable", (), str(error))]
    result = {"ok": not errors, "errors": errors}
    if not errors and options.command == "inspect":
        result["exchange"] = inspect_exchange(document)
    print(json.dumps(result, ensure_ascii=True, indent=2, allow_nan=False))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
