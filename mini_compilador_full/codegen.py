
from typing import List, Tuple
from ast_nodes import Program, Assign, ExprStmt, Expr, Num, Var, BinOp

class Codegen:
    def __init__(self):
        self.code: List[str] = []
        self.temp = 1

    def new_temp(self) -> str:
        t = f"t{self.temp}"; self.temp += 1; return t

    def gen_expr(self, e: Expr) -> Tuple[str, List[str]]:
        if isinstance(e, Num): return e.value, []
        if isinstance(e, Var): return e.name, []
        if isinstance(e, BinOp):
            a, ca = self.gen_expr(e.left)
            b, cb = self.gen_expr(e.right)
            t = self.new_temp()
            return t, ca + cb + [f"{t} = {a} {e.op} {b}"]
        raise ValueError("Expr desconhecida")

    def gen_program(self, p: Program) -> List[str]:
        self.code.clear(); self.temp = 1
        for s in p.statements:
            if isinstance(s, Assign):
                v, c = self.gen_expr(s.expr); self.code.extend(c); self.code.append(f"{s.name} = {v}")
            elif isinstance(s, ExprStmt):
                v, c = self.gen_expr(s.expr); self.code.extend(c); self.code.append(f"# result {v}")
        return self.code
