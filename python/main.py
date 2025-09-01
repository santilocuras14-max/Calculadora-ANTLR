from antlr4 import *
from LabeledExprLexer import LabeledExprLexer
from LabeledExprParser import LabeledExprParser
from EvalVisitor import EvalVisitor
import sys

def main():
    if len(sys.argv) > 1:
        input_stream = FileStream(sys.argv[1], encoding='utf-8')
    else:
        input_stream = StdinStream()
    lexer = LabeledExprLexer(input_stream)
    tokens = CommonTokenStream(lexer)
    parser = LabeledExprParser(tokens)
    tree = parser.prog()
    EvalVisitor().visit(tree)

if __name__ == "__main__":
    main()
