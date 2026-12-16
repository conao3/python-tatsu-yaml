import json
from importlib.resources import files
from typing import Any

import tatsu

type JSONValue = str | int | float | bool | None | list[JSONValue] | dict[str, JSONValue]


class Parser:
    def __init__(self) -> None:
        grammar = files(__package__).joinpath("grammar.ebnf").read_text(encoding="utf-8")
        self.model = tatsu.compile(grammar)

    def read(self, inpt: str) -> list[Any]:
        """Parse a JSON document and return its raw TatSu tree."""
        return self.model.parse(inpt)

    def loads(self, inpt: str) -> JSONValue:
        """Parse a JSON document and return its native Python value."""
        return _decode_value(self.read(inpt))


def _decode_value(tree: list[Any]) -> JSONValue:
    _, node, _ = tree
    if isinstance(node, str):
        return json.loads(node)
    if node[0] == "[":
        _, elements, _ = node
        # TatSu's join includes separators between array elements and object members.
        return [_decode_value(element) for element in elements[::2]]

    _, _, members, _ = node
    result = {}
    for _, key, _, _, _, value, _ in members[::2]:
        result[json.loads(key)] = _decode_value(value)
    return result
