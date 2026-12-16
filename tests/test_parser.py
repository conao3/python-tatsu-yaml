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
    inner_object = ["", ["{", "", [["", '"b"', "", ":", "", ["", "null", ""], ""]], "}"], ""]
    array = ["", ["[", [inner_object], "]"], ""]
    outer_object = ["{", "", [["", '"a"', "", ":", "", array, ""]], "}"]
    assert p.read('{"a":[{"b":null}]}') == ["", outer_object, ""]


@pytest.mark.parametrize(
    "inpt",
    ["", "[1,]", '{"a" 1}', "{'a': 1}", "1 2", "True"],
)
def test_invalid_json(p, inpt):
    with pytest.raises(FailedParse):
        p.read(inpt)


def test_rep_prints_parse_tree():
    assert main.rep("[true]") == "['', ['[', [['', 'true', '']], ']'], '']"


@pytest.mark.parametrize("token", ["-0", "-42", "1e2", "1e-2", "-2.5E+10", "0.001"])
def test_number_keeps_original_token(p, token):
    assert p.read(token) == ["", token, ""]


@pytest.mark.parametrize(
    "token",
    [
        r'"\""',
        r'"\\"',
        r'"\/"',
        r'"\b\f\n\r\t"',
        r'"\u263a"',
        r'"\ud834\udd1e"',
        '"カフェ"',
    ],
)
def test_string_keeps_original_token(p, token):
    assert p.read(token) == ["", token, ""]


@pytest.mark.parametrize(
    "inpt",
    [
        "00",
        "-01",
        "[00]",
        "+1",
        ".1",
        "1.",
        "1e",
        "1e+",
        "NaN",
        "Infinity",
        "--1",
        "١",
        "1\u00a0",
        "[1,\v2]",
        '{"a":\f0}',
        '"line\nbreak"',
        '"tab\there"',
        '"nul\x00"',
        r'"\x00"',
        r'"\u000"',
        r'"\uDDDX"',
        r'{"bad\q": false}',
        '{"a": 1,}',
    ],
)
def test_rejects_non_json_tokens(p, inpt):
    with pytest.raises(FailedParse):
        p.read(inpt)


def test_loads_decodes_nested_values(p):
    source = (
        ' \t\r\n{ "label": "カフェ", "number": -1.25e2, "items": [1, true, false, null, [], {}] } '
    )
    result = p.loads(source)
    assert result == {"label": "カフェ", "number": -125.0, "items": [1, True, False, None, [], {}]}
    assert isinstance(result["number"], float)
    assert type(result["items"][0]) is int
    assert result["items"][1] is True
    assert result["items"][2] is False


@pytest.mark.parametrize(
    ("source", "value"),
    [
        ("null", None),
        ("false", False),
        ("true", True),
        (r'"\u0041\n\"\\\/\t"', 'A\n"\\/\t'),
        (r'"\ud834\udd1e"', "\U0001d11e"),
        (r'{"a": "old", "\u0061": ""}', {"a": ""}),
        ("[ ]", []),
        ("{ }", {}),
    ],
)
def test_loads_decodes_scalars_and_keys(p, source, value):
    assert p.loads(source) == value


def test_loads_rejects_invalid_input_and_keeps_read_unchanged(p):
    with pytest.raises(FailedParse):
        p.loads('[ "bad", ]')
    assert p.loads("false") is False
    assert p.read("false") == ["", "false", ""]
