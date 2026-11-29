from lexer import Token

def validate_postfix_pda(tokens: list[Token], verbose: bool = False) -> bool:
    stack = ['Z0']
    state = 'q0'
    idx = 0

    if verbose:
        print("\n--- Simulasi PDA Postfix (Gambar 1) ---")

    while state not in {'Q5', 'Q4'}:
        top = stack[-1] if stack else None

        # Transisi epsilon pada q2 (validasi operand kedua sebelum kembali ke q1)
        if state == 'q2':
            if top == 'E':
                # epsilon, E -> E (q2 -> q1)
                state = 'q1'
                if verbose: print(f"Transisi: ε, E -> E   | State: q1 | Stack: {stack}")
            elif top == 'Z0':
                # epsilon, Z0 -> Z0 (q2 -> Q4, error: kekurangan operand)
                state = 'Q4'
                if verbose: print(f"Transisi: ε, Z0 -> Z0 | State: Q4 (Error: underflow operand)")
            else:
                state = 'Q4'
            continue

        # Transisi epsilon pada Q3 (validasi akhir stack)
        if state == 'Q3':
            if top == 'Z0':
                # epsilon, Z0 -> Z0 (Q3 -> Q5, Accept)
                state = 'Q5'
                if verbose: print(f"Transisi: ε, Z0 -> Z0 | State: Q5 (Accepted)")
            else:
                # epsilon, E -> E (Q3 -> Q4, error: kelebihan operand)
                state = 'Q4'
                if verbose: print(f"Transisi: ε, E -> E   | State: Q4 (Error: sisa operand di stack)")
            continue

        if idx >= len(tokens):
            state = 'Q4'
            break

        curr_token = tokens[idx]
        a = curr_token.type

        if a == '!':
            state = 'Q4'
            break

        if state == 'q0':
            if a == 'd' and top == 'Z0':
                # d, Z0 -> E Z0
                stack.append('E')
                state = 'q1'
                idx += 1
                if verbose: print(f"Input: {curr_token.lexeme:<3} | d, Z0 -> E Z0 | State: q1 | Stack: {stack}")
            elif a in {'o', '$'} and top == 'Z0':
                # o, Z0 -> Z0 atau $, Z0 -> Z0 (q0 -> Q4)
                state = 'Q4'
                if verbose: print(f"Input: {curr_token.lexeme:<3} | Error di q0: input tidak dimulai dengan operand")
            else:
                state = 'Q4'

        elif state == 'q1':
            if a == 'd' and top == 'E':
                # d, E -> E E (push 'E')
                stack.append('E')
                idx += 1
                if verbose: print(f"Input: {curr_token.lexeme:<3} | d, E -> E E   | State: q1 | Stack: {stack}")
            elif a == 'o' and top == 'E':
                # o, E -> epsilon (pop 1 'E', pindah ke q2)
                stack.pop()
                state = 'q2'
                idx += 1
                if verbose: print(f"Input: {curr_token.lexeme:<3} | o, E -> ε     | State: q2 | Stack: {stack}")
            elif a == '$' and top == 'E':
                # $, E -> epsilon (pop hasil akhir 'E', pindah ke Q3)
                stack.pop()
                state = 'Q3'
                idx += 1
                if verbose: print(f"Input: {curr_token.lexeme:<3} | $, E -> ε     | State: Q3 | Stack: {stack}")
            else:
                state = 'Q4'

    return state == 'Q5'