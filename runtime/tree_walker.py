from runtime.ast_nodes import *


def execute(program, variables):
    for node in program.statements:
        exec_node(node, variables)


def exec_node(node, variables):
    if isinstance(node, SetNode):
        variables[node.name] = eval_node(node.value, variables)
    elif isinstance(node, PrintNode):
        print(eval_node(node.value, variables))
    elif isinstance(node, ForNode):
        for v in range(node.start, node.end):
            variables[node.var] = v
            for stmt in node.body:
                exec_node(stmt, variables)


def eval_node(node, variables):
    if isinstance(node, NumberNode):
        return node.value
    if isinstance(node, VarNode):
        return variables[node.name]
    if isinstance(node, BinOpNode):
        left = eval_node(node.left, variables)
        right = eval_node(node.right, variables)
        if node.op == '+':
            return left + right
        if node.op == '-':
            return left - right
        if node.op == '*':
            return left * right
        if node.op == '/':
            return left / right
    if isinstance(node, LiteralNode):
        return node.value
