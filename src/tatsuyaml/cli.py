import argparse
import sys
from pathlib import Path

from tatsu.exceptions import FailedParse

from . import lib

try:
    import readline
except ImportError:
    readline = None


def repl() -> None:
    history_file = None
    if readline is not None:
        try:
            history_file = Path.home() / ".tatsuyaml_history"
            readline.set_history_length(1000)
            readline.read_history_file(history_file)
        except (OSError, RuntimeError):
            pass  # History is optional even if the home directory is unavailable.

    try:
        while True:
            try:
                inpt = input("tatsuyaml> ")
            except EOFError:
                break
            except KeyboardInterrupt:
                print()
                break

            try:
                print(lib.main.rep(inpt))
            except FailedParse as error:
                print(f"tatsuyaml: {error}", file=sys.stderr)
    finally:
        if readline is not None and history_file is not None:
            try:
                readline.write_history_file(history_file)
            except OSError:
                pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Parse JSON with TatSu")
    parser.add_argument("-i", "--input", help="Read a UTF-8 JSON file, or '-' for standard input")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.input is None:
        repl()
        return

    source = "stdin" if args.input == "-" else args.input
    try:
        inpt = (
            sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        )
        print(lib.main.rep(inpt))
    except (OSError, UnicodeError, FailedParse) as error:
        print(f"tatsuyaml: {source}: {error}", file=sys.stderr)
        raise SystemExit(1) from None
