from lexer import Lexer, LexicalError
from parser_ll1 import parse_text as parse_ll1
from parser_bottomup import parse_text_bottomup
from semantic import analyze, SemanticError
from codegen import Codegen


def run_pipeline(src: str):
    print("\n=== Código Fonte ===")
    print(src)

    # === LÉXICO ===
    print("\n=== Tokens ===")
    try:
        for t in Lexer(src).tokens():
            print(f"{t.type:<7} {t.value:<8} (linha {t.line}, col {t.column})")
    except LexicalError as e:
        print(f"Erro léxico na linha {e.line}, coluna {e.column}: {e} (lexema={e.lexeme!r})")
        return

    # === SINTÁTICO (LL(1)) ===
    print("\n=== AST (LL(1)) ===")
    try:
        prog_ll1 = parse_ll1(src)
        print(prog_ll1)
    except Exception as e:
        print("Erro sintático (LL(1)):", e)
        return

    # === SINTÁTICO (Bottom-Up) ===
    print("\n=== AST (Bottom-Up) ===")
    try:
        prog_lr = parse_text_bottomup(src)
        print(prog_lr)
    except Exception as e:
        print("Erro sintático (Bottom-Up):", e)
        return

    # === SEMÂNTICO ===
    print("\n=== Análise Semântica ===")
    try:
        symtab = analyze(prog_ll1)
        print("Tabela de símbolos:", symtab)
    except SemanticError as e:
        print("Erros semânticos:")
        print(e)
        return

    # === GERAÇÃO DE CÓDIGO ===
    print("\n=== Código de Três Endereços ===")
    cg = Codegen()
    code = cg.gen_program(prog_ll1)
    for line in code:
        print(line)


if __name__ == "__main__":
    print("Mini Compilador — Interativo 🧠")
    print("Digite expressões ou blocos de código; exemplo:")
    print("  a = 3 + 4 * 2; b = a / (5 - 2); a + b\n")
    print("Digite 'sair' para encerrar.\n")

    while True:
        src = input(">> ")
        if src.strip().lower() in ("sair", "exit", "quit"):
            print("Encerrando compilador...")
            break
        if not src.strip():
            continue
        run_pipeline(src)
        print("\n" + "-" * 60 + "\n")
