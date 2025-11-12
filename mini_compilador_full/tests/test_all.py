
import unittest
from lexer import Lexer
from parser_ll1 import parse_text as parse_ll1
from parser_bottomup import parse_text_bottomup
from semantic import analyze, SemanticError
from codegen import Codegen

class T(unittest.TestCase):
    def test_lex(self):
        ts = [t.type for t in Lexer("a=2+3;").tokens()]
        self.assertEqual(ts, ["ID","ASSIGN","NUM","PLUS","NUM","SEMI"])

    def test_ll1(self):
        self.assertTrue(len(parse_ll1("x=1; (x+2)").statements)>=2)

    def test_lr(self):
        self.assertTrue(len(parse_text_bottomup("x=1; (x+2)").statements)>=2)

    def test_semantics(self):
        prog = parse_ll1("a=2; b=a/2; a+b")
        self.assertIn("b", analyze(prog))

    def test_div_zero(self):
        with self.assertRaises(SemanticError):
            analyze(parse_ll1("a=1/0"))

    def test_codegen(self):
        code = Codegen().gen_program(parse_ll1("a=3+4*2; a"))
        self.assertTrue(any(line.startswith("t") for line in code))

if __name__ == "__main__":
    unittest.main()
