grammar LabeledExpr;

// ===== Parser rules =====
prog: stat+ ;

stat
 : NEWLINE                                                   # blank
 | ID '=' expr NEWLINE                                       # assign
 | (PRINT | IMPRIMIR) expr NEWLINE                           # printExpr
 | (MODE | MODO) m=(DEG|RAD|GRADOS|RADIANES) NEWLINE         # setMode
 | expr NEWLINE                                              # exprStat
 ;

expr
 : expr '!'                              # factorial
 | func '(' expr ')'                     # funcCall
 | expr op=('*'|'/') expr                # MulDiv
 | expr op=('+'|'-') expr                # AddSub
 | atom                                  # atomOnly
 ;

atom
 : INT
 | FLOAT
 | ID
 | '(' expr ')'
 ;

// Acceptable functions: Sin, Cos, Tan, Sqrt, Ln, Log (+ alias Sen)
func: SIN | SEN | COS | TAN | SQRT | LN | LOG ;

// ===== Lexer rules =====
PRINT: 'print' ;
IMPRIMIR: 'imprimir' ;

MODE: 'mode' ;
MODO: 'modo' ;

DEG: 'deg' ;
GRADOS: 'grados' ;

RAD: 'rad' ;
RADIANES: 'radianes' ;

SIN: 'Sin' ;
SEN: 'Sen' ;
COS: 'Cos' ;
TAN: 'Tan' ;
SQRT: 'Sqrt' ;
LN: 'Ln' ;
LOG: 'Log' ;

ID: [a-zA-Z_][a-zA-Z_0-9]* ;

FLOAT
 : [0-9]+ '.' [0-9]*
 | '.' [0-9]+
 ;

INT: [0-9]+ ;

NEWLINE: ('\r'? '\n')+ ;
WS: [ \t]+ -> skip ;
