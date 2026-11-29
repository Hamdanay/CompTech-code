from lexer import Token

def validate_prefix_pda(tokens: list[Token], verbose: bool = False) -> bool:
    stack = ['Z0']
    state = 'q0'
    idx = 0

    if verbose:
        print("\n--- Simulasi PDA Prefix (Gambar 2) ---")

    while state not in {'q3', 'q2'}:
        top = stack[-1] if stack else None

        # Transisi epsilon inisialisasi: ε, Z0 -> R Z0
        if state == 'q0':
            if top == 'Z0':
                stack.append('R')
                state = 'q1'
                if verbose: print(f"Transisi: ε, Z0 -> R Z0 | State: q1 | Stack: {stack}")
            else:
                state = 'q2'
            continue

        if idx >= len(tokens):
            state = 'q2'
            break

        curr_token = tokens[idx]
        a = curr_token.type

        if a == '!':
            state = 'q2'
            break

        if state == 'q1':
            if a == 'o':
                if top == 'R':
                    # o, R -> R R (pop 1 R, push 2 R -> net tambah 1 R)
                    stack.append('R')
                    idx += 1
                    if verbose: print(f"Input: {curr_token.lexeme:<3} | o, R -> R R   | State: q1 | Stack: {stack}")
                elif top == 'Z0':
                    # o, Z0 -> Z0 (kelebihan operator)
                    state = 'q2'
                    if verbose: print(f"Input: {curr_token.lexeme:<3} | o, Z0 -> Z0   | State: q2 (Error: kelebihan operator)")
                else:
                    state = 'q2'

            elif a == 'd':
                if top == 'R':
                    # d, R -> epsilon (pop 1 R)
                    stack.pop()
                    idx += 1
                    if verbose: print(f"Input: {curr_token.lexeme:<3} | d, R -> ε     | State: q1 | Stack: {stack}")
                elif top == 'Z0':
                    # d, Z0 -> Z0 (kelebihan operand)
                    state = 'q2'
                    if verbose: print(f"Input: {curr_token.lexeme:<3} | d, Z0 -> Z0   | State: q2 (Error: kelebihan operand)")
                else:
                    state = 'q2'

            elif a == '$':
                if top == 'Z0':
                    # $, Z0 -> Z0 (Accepted)
                    state = 'q3'
                    idx += 1
                    if verbose: print(f"Input: {curr_token.lexeme:<3} | $, Z0 -> Z0   | State: q3 (Accepted)")
                elif top == 'R':
                    # $, R -> R (kekurangan operand)
                    state = 'q2'
                    if verbose: print(f"Input: {curr_token.lexeme:<3} | $, R -> R     | State: q2 (Error: kekurangan operand)")
                else:
                    state = 'q2'
            else:
                state = 'q2'

    return state == 'q3'