from lexer import tokenize
from pda_postfix import validate_postfix_pda
from pda_prefix import validate_prefix_pda

def run_test():
    test_cases_postfix = [
        ("harga pajak + 100 *", True),   # Valid
        ("2 3 +", True),                  # Valid
        ("2 +", False),                   # Kurang operand
        ("2 3 4 +", False),               # Kelebihan operand
        ("+ 2 3", False)                  # Format prefix (harus ditolak di postfix)
    ]

    test_cases_prefix = [
        ("+ * 2 3 4", True),              # Valid
        ("+ harga * pajak 100", True),    # Valid
        ("+ 2", False),                   # Kurang operand
        ("+ 2 3 4", False),               # Kelebihan operand
        ("2 3 +", False)                  # Format postfix (harus ditolak di prefix)
    ]

    print("==================================================")
    print("      TESTING PDA POSTFIX (SHIFT-REDUCE)          ")
    print("==================================================")
    for expr, expected in test_cases_postfix:
        tokens = tokenize(expr)
        result = validate_postfix_pda(tokens, verbose=False)
        status = "PASSED" if result == expected else "FAILED"
        print(f"[{status}] \"{expr}\" -> {'VALID' if result else 'INVALID'}")

    print("\n==================================================")
    print("      TESTING PDA PREFIX (TOP-DOWN PREDICTIVE)    ")
    print("==================================================")
    for expr, expected in test_cases_prefix:
        tokens = tokenize(expr)
        result = validate_prefix_pda(tokens, verbose=False)
        status = "PASSED" if result == expected else "FAILED"
        print(f"[{status}] \"{expr}\" -> {'VALID' if result else 'INVALID'}")

if __name__ == "__main__":
    run_test()