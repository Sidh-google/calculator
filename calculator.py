"""Basic calculator module for performing arithmetic operations."""

SUPPORTED_OPERATORS = ('+', '-', '*', '/')


def calculate(a: float, b: float, operator: str) -> float | str:
    """Perform arithmetic operation on two numbers.

    Args:
        a: First operand.
        b: Second operand.
        operator: One of '+', '-', '*', '/'.

    Returns:
        Numeric result or an error message string.
    """
    if operator == '+':
        return a + b
    if operator == '-':
        return a - b
    if operator == '*':
        return a * b
    if operator == '/':
        if b == 0:
            return "Error: Division by zero"
        return a / b
    return f"Error: Unsupported operator '{operator}'. Use one of {SUPPORTED_OPERATORS}"


def get_number(prompt: str) -> float:
    """Prompt the user for a numeric value, retrying on invalid input.

    Args:
        prompt: Message displayed to the user.

    Returns:
        Validated float value entered by the user.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def get_operator() -> str:
    """Prompt the user for an arithmetic operator, retrying on invalid input.

    Returns:
        Valid operator string entered by the user.
    """
    while True:
        operator = input(f"Enter operator {SUPPORTED_OPERATORS}: ").strip()
        if operator in SUPPORTED_OPERATORS:
            return operator
        print(f"Invalid operator. Choose from {SUPPORTED_OPERATORS}.")


def main() -> None:
    """Entry point for the basic calculator."""
    print("=== Basic Calculator ===")

    first = get_number("Enter first number: ")
    second = get_number("Enter second number: ")
    operator = get_operator()

    result = calculate(first, second, operator)
    print(f"Result: {first} {operator} {second} = {result}")


if __name__ == "__main__":
    main()
