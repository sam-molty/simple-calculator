#!/usr/bin/env python3
"""
Simple calculator application.
Supports basic arithmetic operations: +, -, *, /, **, %
"""

def calculate(num1: float, num2: float, operator: str) -> float:
    """Perform calculation based on operator."""
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return num1 / num2
    elif operator == '**':
        return num1 ** num2
    elif operator == '%':
        return num1 % num2
    else:
        raise ValueError(f"Unsupported operator: {operator}")

def main():
    """Interactive calculator."""
    print("Simple Calculator")
    print("Supported operators: +, -, *, /, **, %")
    print("Enter 'quit' to exit.\n")
    
    while True:
        try:
            user_input = input("Enter expression (e.g., 5 + 3): ").strip()
            if user_input.lower() in ('quit', 'exit', 'q'):
                print("Goodbye!")
                break
            
            # Parse input
            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Please use: <number> <operator> <number>")
                continue
            
            num1_str, operator, num2_str = parts
            num1 = float(num1_str)
            num2 = float(num2_str)
            
            result = calculate(num1, num2, operator)
            print(f"Result: {result}\n")
        
        except ValueError as e:
            print(f"Error: {e}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()