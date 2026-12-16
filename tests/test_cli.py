import subprocess
import sys
from types import SimpleNamespace

from tatsuyaml import cli


def run_cli(*args, input=None):
    return subprocess.run(
        [sys.executable, "-m", "tatsuyaml", *args],
        input=input,
        capture_output=True,
        encoding="utf-8",
        check=False,
    )


def test_cli_prints_parse_tree_for_utf8_file(tmp_path):
    path = tmp_path / "values.json"
    path.write_text(' "カフェ" \r\n', encoding="utf-8")

    result = run_cli("--input", str(path))

    assert result.returncode == 0
    assert result.stdout == """['', '"カフェ"', '']\n"""
    assert result.stderr == ""


def test_cli_reads_stdin_without_prompt():
    result = run_cli("-i", "-", input=" \n-2e3\n")

    assert result.returncode == 0
    assert result.stdout == "['', '-2e3', '']\n"
    assert result.stderr == ""


def test_cli_reports_parse_error_without_traceback():
    result = run_cli("-i", "-", input="[1,]\n")

    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.startswith("tatsuyaml: stdin:")
    assert "Traceback" not in result.stderr


def test_cli_reports_missing_file(tmp_path):
    path = tmp_path / "missing.json"

    result = run_cli("-i", str(path))

    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.startswith(f"tatsuyaml: {path}:")
    assert "Traceback" not in result.stderr


def test_cli_reports_invalid_utf8_file(tmp_path):
    path = tmp_path / "invalid.json"
    path.write_bytes(b'"\xff"')

    result = run_cli("-i", str(path))

    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.startswith(f"tatsuyaml: {path}:")
    assert "utf-8" in result.stderr


def test_repl_reports_bad_input_and_keeps_running_without_readline(monkeypatch, capsys):
    values = iter(["{", "true"])

    def read_line(prompt):
        assert prompt == "tatsuyaml> "
        try:
            return next(values)
        except StopIteration:
            raise EOFError from None

    monkeypatch.setattr(cli, "readline", None)
    monkeypatch.setattr("builtins.input", read_line)

    cli.repl()

    output = capsys.readouterr()
    assert output.out == "['', 'true', '']\n"
    assert output.err.startswith("tatsuyaml: ")
    assert "Traceback" not in output.err


def test_repl_loads_and_saves_history(monkeypatch, tmp_path):
    monkeypatch.setattr(cli.Path, "home", lambda: tmp_path)
    calls = []

    def stop(prompt):
        raise EOFError

    monkeypatch.setattr("builtins.input", stop)
    monkeypatch.setattr(
        cli,
        "readline",
        SimpleNamespace(
            set_history_length=lambda length: calls.append(("length", length)),
            read_history_file=lambda path: calls.append(("read", path)),
            write_history_file=lambda path: calls.append(("write", path)),
        ),
    )

    cli.repl()

    history_file = tmp_path / ".tatsuyaml_history"
    assert calls == [("length", 1000), ("read", history_file), ("write", history_file)]


def test_repl_tolerates_missing_or_unwritable_history(monkeypatch, tmp_path, capsys):
    values = iter(["null"])

    def read_line(prompt):
        try:
            return next(values)
        except StopIteration:
            raise EOFError from None

    def fail(path):
        raise PermissionError(path)

    monkeypatch.setattr(cli.Path, "home", lambda: tmp_path)
    monkeypatch.setattr("builtins.input", read_line)
    monkeypatch.setattr(
        cli,
        "readline",
        SimpleNamespace(
            set_history_length=lambda length: None,
            read_history_file=fail,
            write_history_file=fail,
        ),
    )

    cli.repl()
    assert capsys.readouterr().out == "['', 'null', '']\n"
