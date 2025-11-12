
from lexer import Lexer
from ast_nodes import Program, Assign, ExprStmt, Num, Var, BinOp

class SyntaxErrorLR(Exception):
    pass

prec = {'+':1, '-':1, '*':2, '/':2}

def apply_op(vals, op):
    if len(vals) < 2:
        raise SyntaxErrorLR("Operandos insuficientes")
    right = vals.pop()
    left = vals.pop()
    vals.append(BinOp(op, left, right))

def parse_expr_tokens(toks):
    vals = []
    ops = []
    for t in toks:
        if t.type == 'NUM':
            vals.append(Num(t.value))
        elif t.type == 'ID':
            vals.append(Var(t.value))
        elif t.type == 'LPAREN':
            ops.append('(')
        elif t.type == 'RPAREN':
            while ops and ops[-1] != '(':
                apply_op(vals, ops.pop())
            if not ops or ops[-1] != '(':
                raise SyntaxErrorLR("Parêntese desbalanceado")
            ops.pop()
        elif t.type in ('PLUS','MINUS','TIMES','DIV'):
            sym = {'PLUS':'+','MINUS':'-','TIMES':'*','DIV':'/'}[t.type]
            while ops and ops[-1] != '(' and prec[ops[-1]] >= prec[sym]:
                apply_op(vals, ops.pop())
            ops.append(sym)
        else:
            raise SyntaxErrorLR(f"Token inesperado em expressão: {t.type}")
    while ops:
        if ops[-1] == '(':
            raise SyntaxErrorLR("Parêntese desbalanceado no final")
        apply_op(vals, ops.pop())
    if len(vals) != 1:
        raise SyntaxErrorLR("Expressão inválida (redução incompleta)")
    return vals[0]

def parse_text_bottomup(text: str) -> Program:
    toks = list(Lexer(text).tokens())
    segments = []
    start = 0
    for i, t in enumerate(toks):
        if t.type == 'SEMI':
            if i > start:
                segments.append(toks[start:i])
            start = i+1
    if start < len(toks):
        segments.append(toks[start:])
    stmts = []
    for seg in segments:
        if not seg:
            continue
        if len(seg) >= 3 and seg[0].type == 'ID' and seg[1].type == 'ASSIGN':
            name = seg[0].value
            expr = parse_expr_tokens(seg[2:])
            stmts.append(Assign(name, expr))
        else:
            expr = parse_expr_tokens(seg)
            stmts.append(ExprStmt(expr))
    return Program(stmts)
