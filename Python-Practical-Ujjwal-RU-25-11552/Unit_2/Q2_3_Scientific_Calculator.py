# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 2
# Question No: 2.3

# Fault-tolerant scientific calculator and calculation history
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(operation, value, second=None):
    if operation == "add":
        return value + second
    if operation == "subtract":
        return value - second
    if operation == "multiply":
        return value * second
    if operation == "divide":
        return value / second
    if operation == "power":
        return value ** second
    if operation == "sqrt":
        if value < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(value)
    if operation == "log":
        return math.log(value)
    if operation == "sin":
        return math.sin(math.radians(value))
    if operation == "cos":
        return math.cos(math.radians(value))
    if operation == "tan":
        return math.tan(math.radians(value))
    raise ValueError("Unknown operation")

while True:
    print("\nOperations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan")
    print("Type exit to stop.")
    op = input("Operation: ").strip().lower()
    if op == "exit":
        break

    try:
        a = float(input("First value: "))
        b = None
        if op in ("add", "subtract", "multiply", "divide", "power"):
            b = float(input("Second value: "))
        result = calculate(op, a, b)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((op, a, b, result))
    finally:
        print("Audit: calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
