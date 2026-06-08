from runtime.subprocesses.tokenizer import tokenize

#Resolver
def resolve(tokens, variables):
    resolved = []

    for t in tokens:
        if t in variables:
            resolved.append(str(variables[t]))
        else:
            resolved.append(t)

    return resolved

#Convert to Polish Notation
def to_rpn(tokens):
    output = []
    ops = []

    precedence = {
        "+": 1,
        "-": 1,
        "*": 2,
        "/": 2
    }

    for t in tokens:
        if t.replace(".", "", 1).isdigit():
            output.append(t)

        elif t in precedence:
            while ops and ops[-1] in precedence and precedence[ops[-1]] >= precedence[t]:
                output.append(ops.pop())
            ops.append(t)

        elif t == "(":
            ops.append(t)

        elif t == ")":
            while ops and ops[-1] != "(":
                output.append(ops.pop())
            ops.pop()

    while ops:
        output.append(ops.pop())

    return output

#Evaluate Polish Notation
def eval_rpn(tokens):
    stack = []

    for t in tokens:
        if t.replace(".", "", 1).isdigit():
            stack.append(float(t))

        else:
            b = stack.pop()
            a = stack.pop()

            if t == "+":
                stack.append(a + b)
            elif t == "-":
                stack.append(a - b)
            elif t == "*":
                stack.append(a * b)
            elif t == "/":
                stack.append(a / b)

    return stack[0]

# Driver function
def eval_expr(expr, variables):
    tokens = tokenize(expr)
    tokens = resolve(tokens, variables)
    rpn = to_rpn(tokens)
    return eval_rpn(rpn)