from lexer import tokenize
from pda_postfix import validate_postfix_pda
from pda_prefix import validate_prefix_pda

def run_test():

    print("==================================================")
    print("||              PILIH NOTASI PDA                ||")
    print("==================================================")
    print("||                                              ||")
    print("||              1. Postfix                      ||")
    print("||              2. Prefix                       ||")
    print("||                                              ||")
    print("==================================================")
    notation_choice = int(input("Pilih Notasi[1 | 2]: "))

    if notation_choice == 1:
        print("\n==================================================")
        print("||    TESTING PDA POSTFIX (SHIFT-REDUCE)        ||")
        print("==================================================")
        expr = input("Masukkan Ekspresi: ")
        expected = int(input("Ekspektasi output [0 (True)| 1 (False)]: "))
        if expected == 0:
            expected = True
        elif expected == 1:
            expected = False
        else:
            print("Invalid Verbose")
            exit(1)
        
        tokens = tokenize(expr)
        result = validate_postfix_pda(tokens, verbose=False)
        status = "PASSED" if result == expected else "FAILED"
        print(f"[{status}] \"{expr}\" -> {'VALID' if result else 'INVALID'}")

    elif notation_choice == 2:
        print("\n==================================================")
        print("||    TESTING PDA PREFIX (TOP-DOWN PREDICTIVE)  ||")
        print("==================================================")
        expr = input("Masukkan Ekspresi: ")
        expected = int(input("Ekspektasi output [0 (True)| 1 (False)]: "))
        if expected == 0:
            expected = True
        elif expected == 1:
            expected = False
        else:
            print("Invalid Verbose")
            exit(1)

        tokens = tokenize(expr)
        result = validate_prefix_pda(tokens, verbose=False)
        status = "PASSED" if result == expected else "FAILED"
        print(f"[{status}] \"{expr}\" -> {'VALID' if result else 'INVALID'}")

    else:
        print("Invalid Notation")

if __name__ == "__main__":
    run_test()