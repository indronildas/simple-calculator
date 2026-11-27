"""Simple command line calculator."""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
def power(a, b):
    return a ** b

OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "**": power,
}

def main():
    print("Simple Calculator")
    print("Operations: " + " ".join(OPERATIONS))
    try:
        a = float(input("Enter first number: "))
        op = input("Enter operation: ").strip()
        b = float(input("Enter second number: "))
    except ValueError:
        print("Invalid number entered.")
        return

    if op not in OPERATIONS:
        print("Unknown operation.")
        return

    try:
        result = OPERATIONS[op](a, b)
    except ValueError as error:
        print("Error:", error)
        return

    print("Result:", result)

if __name__ == "__main__":
    main()