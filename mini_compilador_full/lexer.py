
from dataclasses import dataclass
import re
from typing import Iterator, Optional

@dataclass(frozen=True)
class Token:
    type: str
    value: str
    line: int
    column: int

class LexicalError(Exception):
    def __init__(self, message: str, line: int, column: int, lexeme: Optional[str] = None):
        super().__init__(message)
        self.line = line
        self.column = column
        self.lexeme = lexeme

class Lexer:
    token_specification = [
        ("NUM",     r'(?:\d+\.\d*|\.\d+|\d+)'),
        ("ID",      r'[A-Za-z_][A-Za-z_0-9]*'),
        ("ASSIGN",  r'='),
        ("SEMI",    r';'),
        ("PLUS",    r'\+'),
        ("MINUS",   r'-'),
        ("TIMES",   r'\*'),
        ("DIV",     r'/'),
        ("LPAREN",  r'\('),
        ("RPAREN",  r'\)'),
        ("WS",      r'[ \t]+'),
        ("NEWLINE", r'\n'),
        ("MISMATCH", r'.'),
    ]
    master_pat = re.compile('|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_specification))

    def __init__(self, text: str):
        self.text = text
        self.line = 1
        self.column = 1
        self._pos = 0

    def _update_position(self, lexeme: str):
        if '\n' in lexeme:
            parts = lexeme.split('\n')
            self.line += len(parts) - 1
            self.column = 1 + len(parts[-1])
        else:
            self.column += len(lexeme)

    def tokens(self) -> Iterator[Token]:
        for m in self.master_pat.finditer(self.text):
            kind = m.lastgroup
            value = m.group()
            start_pos = m.start()
            if start_pos > self._pos:
                self._update_position(self.text[self._pos:start_pos])
                self._pos = start_pos
            line, col = self.line, self.column

            if kind in ("WS", "NEWLINE"):
                self._update_position(value)
                self._pos = m.end()
                continue
            if kind == "MISMATCH":
                raise LexicalError(f"Caractere inválido: {value!r}", line, col, value)

            tok = Token(kind, value, line, col)
            self._update_position(value)
            self._pos = m.end()
            yield tok

    def tokenize(self) -> list[Token]:
        return list(self.tokens())

if __name__ == "__main__":
    import sys, json
    src = sys.stdin.read()
    lex = Lexer(src)
    toks = [t.__dict__ for t in lex.tokenize()]
    print(json.dumps(toks, ensure_ascii=False, indent=2))
