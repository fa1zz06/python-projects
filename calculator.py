#!/usr/bin/env python3
"""Simple safe REPL calculator using Decimal for high precision.

Features:
- Safe AST-based expression evaluation (no arbitrary code execution)
- Uses `decimal.Decimal` for adjustable precision (big/infinite-like numbers)
- Commands: `help`, `prec N`, `exit`/`quit`
"""
from decimal import Decimal, getcontext
import ast
import sys

getcontext().prec = 50

ALLOWED_NAMES = {
    'pi': Decimal('3.14159265358979323846264338327950288419716939937510'),
    'e': Decimal('2.71828182845904523536028747135266249775724709369995'),
}


def eval_node(node):
    if isinstance(node, ast.Expression):
        return eval_node(node.body)
    if isinstance(node, ast.BinOp):
        left = eval_node(node.left)
        right = eval_node(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            return left / right
        if isinstance(node.op, ast.FloorDiv):
            return left // right
        if isinstance(node.op, ast.Mod):
            return left % right
        if isinstance(node.op, ast.Pow):
            # Prefer integer exponent when possible
            try:
                if right == right.to_integral_value():
                    return left ** int(right)
            except Exception:
                pass
            return left ** right
    if isinstance(node, ast.UnaryOp):
        val = eval_node(node.operand)
        if isinstance(node.op, ast.UAdd):
            return val
        if isinstance(node.op, ast.USub):
            return -val
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return Decimal(str(node.value))
        raise ValueError('Unsupported constant')
    if isinstance(node, ast.Name):
        if node.id in ALLOWED_NAMES:
            return ALLOWED_NAMES[node.id]
        raise ValueError(f'Name {node.id!r} not allowed')
    if isinstance(node, ast.Call):
        raise ValueError('Function calls are not allowed')
    raise ValueError(f'Unsupported expression: {ast.dump(node)}')


def safe_eval(expr: str) -> Decimal:
    parsed = ast.parse(expr, mode='eval')
    return eval_node(parsed)


def format_decimal(d: Decimal) -> str:
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s


def repl():
    print('Simple REPL calculator — type `help` for commands')
    while True:
        try:
            text = input('calc> ').strip()
        except (EOFError, KeyboardInterrupt):
            print('\nBye')
            return

        if not text:
            continue
        if text.lower() in ('exit', 'quit'):
            print('Bye')
            return
        if text.lower() == 'help':
            print('Commands: help, prec N, exit, quit. Type any expression to evaluate.')
            continue
        if text.lower().startswith('prec '):
            try:
                n = int(text.split()[1])
                getcontext().prec = max(2, n)
                print(f'Precision set to {getcontext().prec}')
            except Exception:
                print('Usage: prec N  (N must be an integer)')
            continue

        try:
            result = safe_eval(text)
            print(format_decimal(result))
        except Exception as e:
            print('Error:', e)


if __name__ == '__main__':
    repl()
