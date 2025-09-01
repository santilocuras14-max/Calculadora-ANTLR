# Calculadora ANTLR (Java + Python)

Este repositorio contiene la gramática **LabeledExpr.g4** y evaluadores basados en **Visitor** para **Java** y **Python**, extendidos para soportar:

- Trigonometría: `Sin(x)`, `Cos(x)`, `Tan(x)` *(también alias `Sen(x)`)*
- Raíz cuadrada: `Sqrt(x)`
- Logaritmos: natural `Ln(x)` y en base 10 `Log(x)`
- **Factorial** posfijo `!` (ej.: `5!` → `120`)
- Cambio de **grados**/**radianes** mediante `mode deg` / `mode rad` o `modo grados` / `modo radianes` (por defecto radianes)
- **Impresión** con `print <expr>` o `imprimir <expr>`

La solución sigue el **Capítulo 4** (“A Quick Tour”) de *The Definitive ANTLR 4 Reference* y el patrón **Visitor** (clase `EvalVisitor`).

## Estructura

```
grammar/LabeledExpr.g4          # gramática (extendida y bilingüe)
java/src/EvalVisitor.java       # visitor de evaluación (Java)
java/src/Main.java              # runner Java (lee archivo o STDIN)
python/EvalVisitor.py           # visitor de evaluación (Python)
python/main.py                  # runner Python
python/requirements.txt         # antlr4-python3-runtime
examples/sample.txt             # ejemplos de uso
```

## Requisitos

- **ANTLR 4** (tool + runtime). Cualquier 4.9+ funciona; probado con 4.13.x
- **Java 11+**
- **Python 3.9+** y `pip install -r python/requirements.txt`

> Asegúrate de tener el JAR de ANTLR en el classpath y los alias de ayuda (`antlr4`, `grun`).

## Generar y Ejecutar (Java)

Desde la raíz del repo:

```bash
# 1) Generar lexer/parser de Java
antlr4 -Dlanguage=Java -visitor -no-listener -o java/src grammar/LabeledExpr.g4

# 2) Compilar
javac -cp .:antlr-4.13.1-complete.jar java/src/*.java

# 3) Ejecutar con archivo (o sin archivo para usar STDIN)
java -cp .:antlr-4.13.1-complete.jar java/src Main examples/sample.txt
```

## Generar y Ejecutar (Python)

```bash
# 1) (opcional) crear venv e instalar runtime
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r python/requirements.txt

# 2) Generar lexer/parser de Python
antlr4 -Dlanguage=Python3 -visitor -no-listener -o python grammar/LabeledExpr.g4

# 3) Ejecutar
python python/main.py examples/sample.txt
```

## Sintaxis del mini-lenguaje

- **Asignación**: `x = 42`
- **Imprimir**: `print <expr>` o `imprimir <expr>`
- **Modo angular**: `mode deg` / `mode rad` o `modo grados` / `modo radianes`
- **Expresiones**: `+ - * /`, paréntesis, variables, enteros y flotantes
- **Funciones**: `Sin`, `Sen`, `Cos`, `Tan`, `Sqrt`, `Ln`, `Log`
- **Factorial**: `!` (posfijo sobre la subexpresión previa)

### Dominios y errores
- `Sqrt(x)` requiere `x >= 0`
- `Ln(x)` y `Log(x)` requieren `x > 0`
- `n!` requiere entero no negativo (se acepta `5.0!` si es integral)

## Prueba rápida

```bash
# Java
antlr4 -Dlanguage=Java -visitor -no-listener -o java/src grammar/LabeledExpr.g4
javac -cp .:antlr-4.13.1-complete.jar java/src/*.java
java -cp .:antlr-4.13.1-complete.jar java/src Main examples/sample.txt

# Python
antlr4 -Dlanguage=Python3 -visitor -no-listener -o python grammar/LabeledExpr.g4
python python/main.py examples/sample.txt
```

Salida esperada (resumen):
```
Modo: grados
0.5
1.0
0.9999999999999999
3.0
0.9999999998311266
3.0
120.0
11.0
14.0
Modo: radianes
1.0
```
