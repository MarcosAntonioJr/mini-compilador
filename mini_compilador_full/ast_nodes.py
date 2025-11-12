
from dataclasses import dataclass
from typing import List

@dataclass
class Node: ...
@dataclass
class Program(Node):
    statements: List['Stmt']

@dataclass
class Stmt(Node): ...
@dataclass
class Assign(Stmt):
    name: str
    expr: 'Expr'

@dataclass
class ExprStmt(Stmt):
    expr: 'Expr'

@dataclass
class Expr(Node): ...
@dataclass
class Num(Expr):
    value: str
@dataclass
class Var(Expr):
    name: str
@dataclass
class BinOp(Expr):
    op: str
    left: Expr
    right: Expr
