<p align="center"><img src="docs/assets/banner.png" alt="tatsuyaml: A Python parser built with TatSu that reads JSON now, with YAML planned" width="880"></p>

<p align="center"><strong>A Python parser built with TatSu that reads JSON now, with YAML planned</strong></p>

<p align="center"><a href="https://github.com/conao3/python-tatsu-yaml/actions/workflows/ci.yml"><img src="https://github.com/conao3/python-tatsu-yaml/actions/workflows/ci.yml/badge.svg?branch=master" alt="CI"></a> <a href="LICENSE"><img src="https://img.shields.io/github/license/conao3/python-tatsu-yaml" alt="License"></a> <a href="https://github.com/conao3/python-tatsu-yaml/stargazers"><img src="https://img.shields.io/github/stars/conao3/python-tatsu-yaml?style=flat" alt="GitHub stars"></a></p>

<p align="center"><a href="#features">Features</a> | <a href="#installation">Installation</a> | <a href="#usage">Usage</a> | <a href="#license">License</a></p>

<h1>tatsuyaml</h1>

A YAML parser built with [TatSu](https://github.com/neogeny/TatSu), a Python library for parsing expression grammars.

The parser currently accepts JSON input only. The YAML grammar is not implemented yet.

## Features

- Parse JSON input using TatSu's PEG parser (YAML grammar is planned)
- Interactive REPL with command history
- File-based parsing via CLI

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

This opens a prompt where you can enter JSON content and see the parsed output. Command history is saved to `~/.tatsuyaml_history`.

### Parse a File

Parse a JSON file directly:

```bash
tatsuyaml -i path/to/file.json
```

## License

See [LICENSE](LICENSE) for details.
