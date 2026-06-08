from runtime.subprocesses.evaluate import eval_expr

# Executor: walks and evaluates the AST
def execute_line(lines, i, variables):
    line = lines[i].strip()

    if not line or line.startswith("#"):
        return i

    parts = line.split()
    cmd = parts[0]

    # PRINT
    if cmd == "prt":
        expr = " ".join(parts[1:])

        inner = extract_e(expr)
        if inner:
            print(eval_expr(inner, variables))
        else:
            print(expr)

    # SET
    elif cmd == "set":
        var = parts[1]
        expr = " ".join(parts[2:])

        inner = extract_e(expr)
        if inner:
            variables[var] = eval_expr(inner, variables)
        else:
            variables[var] = eval_expr(expr, variables)

    # FOR LOOP (simple version)
    elif cmd == "f":
        var = parts[1]
        start = int(parts[3])
        end = int(parts[4])

        body = []
        i += 1

        while i < len(lines) and lines[i].strip() != "end":
            body.append(lines[i])
            i += 1

        for v in range(start, end):
            variables[var] = v
            j = 0
            while j < len(body):
                execute_line(body, j, variables)
                j += 1

        return i

    return i


def extract_e(expr):
    if expr.startswith("e(") and expr.endswith(")"):
        return expr[2:-1]
    return None