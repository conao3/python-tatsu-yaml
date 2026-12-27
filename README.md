<p align="center"><img src="docs/assets/banner.png" alt="tatsu-yaml: A Python parser built with TatSu that reads JSON now, with YAML planned" width="880"></p>
<p align="center"><strong>A Python parser built with TatSu that reads JSON now, with YAML planned</strong></p>
<p align="center"><a href="https://github.com/conao3/python-tatsu-yaml/actions/workflows/ci.yml"><img src="https://github.com/conao3/python-tatsu-yaml/actions/workflows/ci.yml/badge.svg?branch=master" alt="CI"></a> <a href="LICENSE"><img src="https://img.shields.io/github/license/conao3/python-tatsu-yaml" alt="License"></a> <a href="https://github.com/conao3/python-tatsu-yaml/stargazers"><img src="https://img.shields.io/github/stars/conao3/python-tatsu-yaml?style=flat" alt="GitHub stars"></a></p>
<p align="center"><a href="#installation">Installation</a> | <a href="#usage">Usage</a> | <a href="#capabilities">Capabilities</a> | <a href="#license">License</a></p>

Experimenting with PEG grammar definitions for configuration formats requires a clean baseline grammar before layering indentation-sensitive rules. `tatsu-yaml` is a Python 3.12+ parser built with TatSu that currently parses JSON documents through a CLI REPL and Python API, with full YAML grammar support planned next.

## Installation

Requires Python 3.12 or newer. Clone the repository and install in editable mode:

```bash
git clone https://github.com/conao3/python-tatsu-yaml.git
cd python-tatsu-yaml
pip install -e .[dev]
```

## Usage

Start the interactive REPL (history is saved to `~/.tatsuyaml_history`), read a file, or parse from standard input:

```bash
tatsuyaml
tatsuyaml -i sample.json
echo '{"tool": "tatsu-yaml", "version": 1}' | tatsuyaml -i -
```

Parse JSON strings or streams directly in Python:

```python
from io import StringIO
from tatsuyaml import Parser

value = Parser.loads('{"enabled": true, "items": [1, 2, 3]}')
print(value)
# {'enabled': True, 'items': [1, 2, 3]}

from_stream = Parser.read(StringIO('{"ok": true}'))
print(from_stream)
# {'ok': True}
```

## Capabilities

- TatSu PEG grammar for JSON objects, arrays, strings, numbers, booleans, and `null`.
- Interactive `tatsuyaml` REPL with persistent command history at `~/.tatsuyaml_history`.
- Non-interactive file and stdin input via `-i file.json` and `-i -`.
- Python API exposing `Parser.loads` and `Parser.read` on Python 3.12+.
- Full YAML syntax support is planned on top of the JSON subset.

## License

Licensed under the [Apache License 2.0](LICENSE). Copyright (c) conao3.
