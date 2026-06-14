from runtime.parser import parse
from runtime.tree_walker import execute


def run_file(path):

    variables = {}

    with open(path) as f:
        lines = f.readlines()

    program = parse(lines)

    execute(program, variables)