<p align="center"><img src="docs/assets/banner.png" alt="tatsu-yaml: A Python parser built with TatSu that reads JSON now, with YAML planned" width="880"></p>

<p align="center"><strong>A Python parser built with TatSu that reads JSON now, with YAML planned</strong></p>

<p align="center"><a href="https://github.com/conao3/python-tatsu-yaml/actions/workflows/ci.yml"><img src="https://github.com/conao3/python-tatsu-yaml/actions/workflows/ci.yml/badge.svg?branch=master" alt="CI"></a> <a href="LICENSE"><img src="https://img.shields.io/github/license/conao3/python-tatsu-yaml" alt="License"></a> <a href="https://github.com/conao3/python-tatsu-yaml/stargazers"><img src="https://img.shields.io/github/stars/conao3/python-tatsu-yaml?style=flat" alt="GitHub stars"></a></p>

<p align="center"><a href="#features">Features</a> | <a href="#installation">Installation</a> | <a href="#usage">Usage</a> | <a href="#license">License</a></p>

<h1>tatsu-yaml</h1>

A JSON parser built with [TatSu](https://github.com/neogeny/TatSu), a Python library for parsing expression grammars.

The parser supports JSON only. A YAML grammar is planned.

## Features

- Parse JSON input using TatSu's PEG parser (YAML grammar is planned)
- Interactive REPL with command history when Python has readline support
- Parse JSON from a UTF-8 file or standard input
- Decode JSON into native Python values

## Requirements

- Python 3.12 or later

## Installation

```bash
pip install tatsuyaml
```

### Development Setup

Clone the repository and install in editable mode:

```bash
git clone https://github.com/conao3/python-tatsu-yaml.git
cd python-tatsu-yaml

python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

Run the tests:

```bash
pytest
```

## Usage

### Interactive REPL

Start the interactive REPL by running:

```bash
tatsuyaml
```

Enter one JSON value per line to see its raw parse tree. On systems with
readline, command history is saved to `~/.tatsuyaml_history`.

### Parse a File or Standard Input

The CLI prints the raw parse tree to standard output. Invalid JSON and file
errors are reported on standard error and exit with status 1.

```bash
tatsuyaml -i path/to/file.json
printf '%s\n' '{"enabled": true}' | tatsuyaml -i -
```

The same commands work with `python -m tatsuyaml` in place of `tatsuyaml`.

### Use the Python API

```python
from tatsuyaml.lib.parser import Parser

parser = Parser()
assert parser.loads('{"enabled": true, "items": [1, null]}') == {
    "enabled": True,
    "items": [1, None],
}
assert parser.read("true") == ["", "true", ""]
```

`loads()` returns regular Python values. If an object repeats a key, the last
value wins. Use `read()` for the existing raw TatSu tree, which preserves token
spellings such as `1e2` and `"\u0041"`. Both methods raise
`tatsu.exceptions.FailedParse` for invalid JSON syntax.

## License

See [LICENSE](LICENSE) for details.
