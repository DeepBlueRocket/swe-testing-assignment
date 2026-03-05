"""
Quick-Calc CLI: Command-line interface for the Quick-Calc application.
Run with: python main.py
"""

from calculator import Calculator


def main():
    calc = Calculator()
    print("=" * 40)
    print("       Welcome to Quick-Calc!")
    print("  Operators: +  -  *  /  | Type 'C' to clear, 'q' to quit")
    print("=" * 40)

    while True:
        try:
            user_input = input("\nEnter expression (e.g. 5 + 3) or command: ").strip()

            if user_input.lower() == "q":
                print("Goodbye!")
                break

            if user_input.upper() == "C":
                calc.clear()
                print("Cleared. Result reset to 0.")
                continue

            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Use: <number> <operator> <number>")
                continue

            a = float(parts[0])
            operator = parts[1]
            b = float(parts[2])

            result = calc.calculate(a, operator, b)
            print(f"Result: {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
