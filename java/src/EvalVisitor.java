import java.util.HashMap;
import java.util.Map;

public class EvalVisitor extends LabeledExprBaseVisitor<Double> {
    private final Map<String, Double> memory = new HashMap<>();
    private boolean degMode = false; // false = radians (default), true = degrees

    private double toRadians(double x) {
        return degMode ? Math.toRadians(x) : x;
    }

    /** stat: ID '=' expr NEWLINE #assign */
    @Override
    public Double visitAssign(LabeledExprParser.AssignContext ctx) {
        String id = ctx.ID().getText();
        Double value = visit(ctx.expr());
        memory.put(id, value);
        return value;
    }

    /** stat: PRINT expr NEWLINE #printExpr */
    @Override
    public Double visitPrintExpr(LabeledExprParser.PrintExprContext ctx) {
        Double value = visit(ctx.expr());
        System.out.println(value);
        return value;
    }

    /** stat: MODE m=(DEG|RAD) NEWLINE #setMode */
    @Override
    public Double visitSetMode(LabeledExprParser.SetModeContext ctx) {
        int t = ctx.m.getType();
        if (t == LabeledExprParser.DEG || t == LabeledExprParser.GRADOS) {
            degMode = true;
            System.out.println("Modo: grados");
        } else { // RAD or RADIANES
            degMode = false;
            System.out.println("Modo: radianes");
        }
        return 0.0;
    }

    /** stat: expr NEWLINE #exprStat */
    @Override
    public Double visitExprStat(LabeledExprParser.ExprStatContext ctx) {
        return visit(ctx.expr());
    }

    /** expr: expr op=('*'|'/') expr #MulDiv */
    @Override
    public Double visitMulDiv(LabeledExprParser.MulDivContext ctx) {
        double left = visit(ctx.expr(0));
        double right = visit(ctx.expr(1));
        switch (ctx.op.getText()) {
            case "*": return left * right;
            default:  return left / right;
        }
    }

    /** expr: expr op=('+'|'-') expr #AddSub */
    @Override
    public Double visitAddSub(LabeledExprParser.AddSubContext ctx) {
        double left = visit(ctx.expr(0));
        double right = visit(ctx.expr(1));
        switch (ctx.op.getText()) {
            case "+": return left + right;
            default:  return left - right;
        }
    }

    /** expr: func '(' expr ')' #funcCall */
    @Override
    public Double visitFuncCall(LabeledExprParser.FuncCallContext ctx) {
        String fn = ctx.func().getText();
        double x = visit(ctx.expr());
        switch (fn) {
            case "Sin":
            case "Sen":  return Math.sin(toRadians(x));
            case "Cos":  return Math.cos(toRadians(x));
            case "Tan":  return Math.tan(toRadians(x));
            case "Sqrt":
                if (x < 0) { System.err.println("error de dominio sqrt: " + x); return Double.NaN; }
                return Math.sqrt(x);
            case "Ln":
                if (x <= 0) { System.err.println("error de dominio ln: " + x); return Double.NaN; }
                return Math.log(x);
            case "Log":
                if (x <= 0) { System.err.println("error de dominio log10: " + x); return Double.NaN; }
                return Math.log10(x);
            default: throw new RuntimeException("Unknown function: " + fn);
        }
    }

    /** expr: expr '!' #factorial */
    @Override
    public Double visitFactorial(LabeledExprParser.FactorialContext ctx) {
        double v = visit(ctx.expr());
        // Only defined for non-negative integers
        long n = Math.round(v);
        if (v < 0 || Math.abs(v - n) > 1e-9) {
            System.err.println("factorial requiere un entero no negativo: " + v);
            return Double.NaN;
        }
        double res = 1.0;
        for (long i = 2; i <= n; i++) res *= i;
        return res;
    }

    /** expr: atom #atomOnly */
    @Override
    public Double visitAtomOnly(LabeledExprParser.AtomOnlyContext ctx) {
        return visit(ctx.atom());
    }

    /** atom: INT | FLOAT | ID | '(' expr ')' */
    @Override
    public Double visitAtom(LabeledExprParser.AtomContext ctx) {
        if (ctx.INT() != null) {
            return Double.valueOf(ctx.INT().getText());
        } else if (ctx.FLOAT() != null) {
            return Double.valueOf(ctx.FLOAT().getText());
        } else if (ctx.ID() != null) {
            String id = ctx.ID().getText();
            return memory.getOrDefault(id, 0.0);
        } else { // RAD or RADIANES
            return visit(ctx.expr());
        }
    }
}
