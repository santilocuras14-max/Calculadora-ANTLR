from antlr4 import *
from LabeledExprVisitor import LabeledExprVisitor
from LabeledExprParser import LabeledExprParser
import math
from typing import Dict

class EvalVisitor(LabeledExprVisitor):
    def __init__(self) -> None:
        super().__init__()
        self.memory: Dict[str, float] = {}
        self.degMode: bool = False  # False = radians (default), True = degrees

    def _to_radians(self, x: float) -> float:
        return math.radians(x) if self.degMode else x

    # stat: ID '=' expr NEWLINE #assign
    def visitAssign(self, ctx:LabeledExprParser.AssignContext):
        id_ = ctx.ID().getText()
        value = self.visit(ctx.expr())
        self.memory[id_] = value
        return value

    # stat: PRINT expr NEWLINE #printExpr
    def visitPrintExpr(self, ctx:LabeledExprParser.PrintExprContext):
        value = self.visit(ctx.expr())
        print(value)
        return value

    # stat: MODE m=(DEG|RAD) NEWLINE #setMode
    def visitSetMode(self, ctx:LabeledExprParser.SetModeContext):
        ttype = ctx.m.type
        if ttype == LabeledExprParser.DEG or ttype == LabeledExprParser.GRADOS:
            self.degMode = True
            print("Modo: grados")
        else:
            self.degMode = False
            print("Modo: radianes")
        return 0.0

    # stat: expr NEWLINE #exprStat
    def visitExprStat(self, ctx:LabeledExprParser.ExprStatContext):
        return self.visit(ctx.expr())

    # expr: expr op=('*'|'/') expr #MulDiv
    def visitMulDiv(self, ctx:LabeledExprParser.MulDivContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        return left * right if ctx.op.text == '*' else left / right

    # expr: expr op=('+'|'-') expr #AddSub
    def visitAddSub(self, ctx:LabeledExprParser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        return left + right if ctx.op.text == '+' else left - right

    # expr: func '(' expr ')' #funcCall
    def visitFuncCall(self, ctx:LabeledExprParser.FuncCallContext):
        fn = ctx.func().getText()
        x = self.visit(ctx.expr())
        if fn == "Sin" or fn == "Sen":
            return math.sin(self._to_radians(x))
        if fn == "Cos":
            return math.cos(self._to_radians(x))
        if fn == "Tan":
            return math.tan(self._to_radians(x))
        if fn == "Sqrt":
            if x < 0:
                print(f"error de dominio sqrt: {x}", file=sys.stderr)  # type: ignore
                return float('nan')
            return math.sqrt(x)
        if fn == "Ln":
            if x <= 0:
                print(f"error de dominio ln: {x}", file=sys.stderr)  # type: ignore
                return float('nan')
            return math.log(x)
        if fn == "Log":
            if x <= 0:
                print(f"error de dominio log10: {x}", file=sys.stderr)  # type: ignore
                return float('nan')
            return math.log10(x)
        raise RuntimeError(f"Unknown function: {fn}")

    # expr: expr '!' #factorial
    def visitFactorial(self, ctx:LabeledExprParser.FactorialContext):
        v = self.visit(ctx.expr())
        n = round(v)
        if v < 0 or abs(v - n) > 1e-9:
            print(f"factorial requiere un entero no negativo: {v}", file=sys.stderr)  # type: ignore
            return float('nan')
        res = 1.0
        for i in range(2, n+1):
            res *= i
        return res

    # expr: atom #atomOnly
    def visitAtomOnly(self, ctx:LabeledExprParser.AtomOnlyContext):
        return self.visit(ctx.atom())

    # atom: INT | FLOAT | ID | '(' expr ')'
    def visitAtom(self, ctx:LabeledExprParser.AtomContext):
        if ctx.INT():
            return float(ctx.INT().getText())
        if ctx.FLOAT():
            return float(ctx.FLOAT().getText())
        if ctx.ID():
            return self.memory.get(ctx.ID().getText(), 0.0)
        return self.visit(ctx.expr())
