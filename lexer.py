from dataclasses import dataclass

@dataclass
class Token:
    type: str    # 'd' (Operand), 'o' (Operator), '$' (End of Input), '!' (Lexical Error)
    lexeme: str  # Nilai asli token

def tokenize(expr: str) -> list[Token]:
    tokens = []
    i = 0
    n = len(expr)

    while i < n:
        if expr[i].isspace():
            i += 1
            continue

        # Operand angka (digit integer)
        if expr[i].isdigit():
            lex = ""
            while i < n and expr[i].isdigit():
                lex += expr[i]
                i += 1
            tokens.append(Token('d', lex))

        # Operand variabel / identifier
        elif expr[i].isalpha() or expr[i] == '_':
            lex = ""
            while i < n and (expr[i].isalnum() or expr[i] == '_'):
                lex += expr[i]
                i += 1
            tokens.append(Token('d', lex))

        # Operator biner (+, -, *, /)
        elif expr[i] in {'+', '-', '*', '/'}:
            tokens.append(Token('o', expr[i]))
            i += 1

        # Karakter tidak sah
        else:
            tokens.append(Token('!', expr[i]))
            i += 1

    tokens.append(Token('$', "EOF"))
    return tokens