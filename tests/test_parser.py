import pytest
from tatsu.exceptions import FailedParse

from tatsuyaml.lib import main, parser


@pytest.fixture(scope="module")
def p():
    return parser.Parser()


@pytest.mark.parametrize(
    "inpt",
    ["0", "42", "2.5", '"foo"', '""', "true", "false", "null"],
)
def test_scalar(p, inpt):
    assert p.read(inpt) == ["", inpt, ""]


def test_surrounding_whitespace(p):
    assert p.read(" \t\n42\r\n") == ["", "42", ""]


def test_empty_array(p):
    assert p.read("[]") == ["", ["[", [], "]"], ""]


def test_array(p):
    assert p.read("[1, 2]") == ["", ["[", [["", "1", ""], ",", ["", "2", ""]], "]"], ""]


def test_empty_object(p):
    assert p.read("{}") == ["", ["{", "", [], "}"], ""]


def test_object(p):
    assert p.read('{"a": 1}') == [
        "",
        ["{", "", [["", '"a"', "", ":", "", ["", "1", ""], ""]], "}"],
        "",
    ]


def test_nested(p):
    assert p.read('{"a":[{"b":null}]}') == [
        "",
        [
            "{",
            "",
            [
                [
                    "",
                    '"a"',
                    "",
                    ":",
                    "",
                    ["", ["[", [["", ["{", "", [["", '"b"', "", ":", "", ["", "null", ""], ""]], "}"], ""]], "]"], ""],
                    "",
                ]
            ],
            "}",
        ],
        "",
    ]


@pytest.mark.parametrize(
    "inpt",
    ["", "[1,]", '{"a" 1}', "{'a': 1}", "1 2", "True"],
)
def test_invalid_json(p, inpt):
    with pytest.raises(FailedParse):
        p.read(inpt)


def test_rep_prints_parse_tree():
    assert main.rep("[true]") == "['', ['[', [['', 'true', '']], ']'], '']"
