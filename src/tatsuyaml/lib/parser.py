import pathlib

import tatsu

class Parser:
    def __init__(self):
        grammar = pathlib.Path(__file__).with_name("grammar.ebnf").read_text()

        self.model = tatsu.compile(grammar)

    def read(self, inpt: str):
        return self.model.parse(inpt)
