
#Tokenizer
def tokenize(expr):
    tokens = []
    current = ""

    for ch in expr:
        if ch in "+-*/()":
            if current:
                tokens.append(current)
                current = ""
            tokens.append(ch)
        elif ch == " ":
            if current:
                tokens.append(current)
                current = ""
        else:
            current += ch

    if current:
        tokens.append(current)

    return tokens
