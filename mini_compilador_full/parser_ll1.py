
from typing import List, Optional
from lexer import Lexer, Token, LexicalError
from ast_nodes import Program, Stmt, Assign, ExprStmt, Expr, Num, Var, BinOp

class SyntaxErrorLL1(Exception):
    def __init__(self, message: str, token: Optional[Token] = None):
        if token:
            message = f"{message} (linha {token.line}, col {token.column}, got {token.type}:{token.value!r})"
        super().__init__(message)

class ParserLL1:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.i = 0

    def peek(self):
        return self.tokens[self.i] if self.i < len(self.tokens) else None

    def eat(self, kind: str):
        tok = self.peek()
        if tok and tok.type == kind:
            self.i += 1
            return tok
        raise SyntaxErrorLL1(f"Esperado token {kind}", tok)

    def parse(self) -> Program:
        stmts = self.parse_stmtlist()
        if self.peek() is not None:
            raise SyntaxErrorLL1("Tokens restantes após fim do programa", self.peek())
        return Program(stmts)

    def parse_stmtlist(self) -> List[Stmt]:
        stmts = [self.parse_stmt()]
        while self.peek() and self.peek().type == "SEMI":
            self.eat("SEMI")
            if self.peek() and self.peek().type not in ("SEMI",):
                stmts.append(self.parse_stmt())
        while self.peek() and self.peek().type == "SEMI":
            self.eat("SEMI")
        return stmts

    def parse_stmt(self) -> Stmt:
        tok = self.peek()
        if tok and tok.type == "ID":
            if self.i + 1 < len(self.tokens) and self.tokens[self.i+1].type == "ASSIGN":
                name = self.eat("ID").value
                self.eat("ASSIGN")
                expr = self.parse_E()
                return Assign(name, expr)
        expr = self.parse_E()
        return ExprStmt(expr)

    def parse_E(self) -> Expr:
        node = self.parse_T()
        while self.peek() and self.peek().type in ("PLUS","MINUS"):
            op = self.eat(self.peek().type).value
            right = self.parse_T()
            node = BinOp(op, node, right)
        return node

    def parse_T(self) -> Expr:
        node = self.parse_F()
        while self.peek() and self.peek().type in ("TIMES","DIV"):
            op = self.eat(self.peek().type).value
            right = self.parse_F()
            node = BinOp(op, node, right)
        return node

    def parse_F(self) -> Expr:
        tok = self.peek()
        if not tok:
            raise SyntaxErrorLL1("Fim inesperado de entrada")
        if tok.type == "LPAREN":
            self.eat("LPAREN")
            node = self.parse_E()
            self.eat("RPAREN")
            return node
        elif tok.type == "ID":
            return Var(self.eat("ID").value)
        elif tok.type == "NUM":
            return Num(self.eat("NUM").value)
        else:
            raise SyntaxErrorLL1("Token inesperado em F", tok)

def parse_text(text: str) -> Program:
    toks = list(Lexer(text).tokens())
    return ParserLL1(toks).parse()
