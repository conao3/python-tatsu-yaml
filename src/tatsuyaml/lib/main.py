from typing import Any

from . import parser

parser_ = parser.Parser()


def READ(x: str) -> list[Any]:
    return parser_.read(x)


def EVAL(x: list[Any], env: dict) -> str:
    return str(x)


def PRINT(x: str) -> str:
    return x


def rep(x: str) -> str:
    return PRINT(EVAL(READ(x), {}))
