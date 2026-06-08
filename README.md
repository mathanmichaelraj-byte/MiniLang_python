# MiniLang

A minimal interpreted scripting language written in Python. MiniLang source files use the `.mc` extension.

## Usage

```bash
python cli.py run <file.mc>
```

## Language Reference

### Variables

Assign a raw value or an evaluated expression to a variable.

```
set x 42
set y e(x + 8)
```

### Expressions

Wrap arithmetic in `e(...)` to evaluate it. Supports `+`, `-`, `*`, `/`, parentheses, and variable references.

```
set result e(10 + (3 * 4))
```

### Print

```
prt hello           # prints literal text
prt e(result * 2)   # prints evaluated expression
```

### For Loop

```
f i in 0 10
    prt e(i)
end
```

Iterates `i` from `0` to `9` (end-exclusive).

### Comments

Lines starting with `#` are ignored.

```
# this is a comment
```

## Project Structure

```
python_interpretor/
├── runtime/
│   ├── subprocesses/
│   │   ├── evaluate.py     # tokenizes, resolves vars, evaluates via RPN
│   │   └── tokenizer.py    # splits expression strings into tokens
│   ├── interpreter.py      # reads .mc file and drives execution
│   ├── executor.py         # dispatches each line to the right handler
│   ├── parser.py           # (in progress)
│   └── environment.py      # (in progress)
├── std/
│   └── builtins.py         # (in progress)
├── cli.py                  # CLI entry point
├── main.py                 # alternative entry point
└── test.mc                 # example script
```

## Example

`test.mc`:
```
set a e(10 + 5)
prt e(a * 2)
prt hello
```

Output:
```
30.0
hello
```
