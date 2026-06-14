from runtime.ast_nodes import *
from runtime.subprocesses.tokenizer import tokenize


class ExprParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def parse(self):
        return self.expr()

    def expr(self):
        left = self.term()
        while self.pos < len(self.tokens) and self.peek() in ('+', '-'):
            op = self.consume()
            right = self.term()
            left = BinOpNode(left, op, right)
        return left

    def term(self):
        left = self.factor()
        while self.pos < len(self.tokens) and self.peek() in ('*', '/'):
            op = self.consume()
            right = self.factor()
            left = BinOpNode(left, op, right)
        return left

    def factor(self):
        t = self.consume()
        if t.replace('.', '', 1).isdigit():
            return NumberNode(float(t))
        if t == '(':
            node = self.expr()
            self.consume()
            return node
        return VarNode(t)

    def peek(self):
        return self.tokens[self.pos]

    def consume(self):
        t = self.tokens[self.pos]
        self.pos += 1
        return t


def parse_expr_text(text):
    tokens = tokenize(text)
    return ExprParser(tokens).parse()


def parse(lines):
    program = Program()
    i = 0
    while i < len(lines):
        line = lines[i].strip()

        if not line or line.startswith('#'):
            i += 1
            continue

        parts = line.split()
        cmd = parts[0]

        if cmd == 'set':
            var = parts[1]
            raw = ' '.join(parts[2:])
            if raw.startswith('e(') and raw.endswith(')'):
                inner = raw[2:-1]
                program.statements.append(SetNode(var, parse_expr_text(inner)))
            else:
                program.statements.append(SetNode(var, parse_expr_text(raw)))

        elif cmd == 'prt':
            raw = ' '.join(parts[1:])
            if raw.startswith('e(') and raw.endswith(')'):
                inner = raw[2:-1]
                program.statements.append(PrintNode(parse_expr_text(inner)))
            else:
                program.statements.append(PrintNode(LiteralNode(raw)))

        elif cmd == 'f':
            var = parts[1]
            start = int(parts[3])
            end = int(parts[4])
            body = []
            i += 1
            depth = 1
            while i < len(lines):
                stripped = lines[i].strip()
                if stripped.startswith('f '):
                    depth += 1
                elif stripped == 'end':
                    depth -= 1
                    if depth == 0:
                        break
                body.append(lines[i])
                i += 1
            program.statements.append(ForNode(var, start, end, parse(body).statements))

        i += 1

    return program
