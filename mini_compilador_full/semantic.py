
from typing import Dict, Tuple, List
from ast_nodes import Program, Assign, ExprStmt, Expr, Num, Var, BinOp

class SemanticError(Exception):
    pass

Type = str  # 'int' | 'float'

def infer_num_type(lexeme: str) -> Type:
    return 'float' if ('.' in lexeme) else 'int'

def unify(t1: Type, t2: Type) -> Type:
    return 'float' if ('float' in (t1, t2)) else 'int'

def analyze_expr(expr: Expr, symtab: Dict[str, Type], errors: List[str]) -> Tuple[Type, bool]:
    if isinstance(expr, Num):
        t = infer_num_type(expr.value)
        is_zero = float(expr.value) == 0.0
        return t, is_zero
    if isinstance(expr, Var):
        if expr.name not in symtab:
            errors.append(f"Variável não declarada: {expr.name}")
            return 'int', False
        return symtab[expr.name], False
    if isinstance(expr, BinOp):
        tL, _ = analyze_expr(expr.left, symtab, errors)
        tR, zeroR = analyze_expr(expr.right, symtab, errors)
        if expr.op == '/' and zeroR:
            errors.append("Divisão por zero detectada estaticamente.")
        if expr.op in ('+','-','*','/'):
            return unify(tL, tR), False
        errors.append(f"Operador inválido: {expr.op}")
        return 'int', False
    errors.append("Expressão desconhecida")
    return 'int', False

def analyze(program: Program) -> Dict[str, Type]:
    symtab: Dict[str, Type] = {}
    errors: List[str] = []
    for s in program.statements:
        if isinstance(s, Assign):
            t, _ = analyze_expr(s.expr, symtab, errors)
            symtab[s.name] = t
        elif isinstance(s, ExprStmt):
            analyze_expr(s.expr, symtab, errors)
    if errors:
        raise SemanticError("\n".join(errors))
    return symtab
