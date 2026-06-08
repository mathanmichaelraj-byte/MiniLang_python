# Interpreter: coordinates parsing and execution
from runtime.executor import execute_line

variables = {}

def run_file(path):
    with open(path, "r") as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        i = execute_line(lines, i, variables)
        i += 1