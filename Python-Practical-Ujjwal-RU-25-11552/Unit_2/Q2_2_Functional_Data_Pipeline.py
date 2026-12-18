# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 2
# Question No: 2.2

# Recursive toolkit, scope, lambda, map and filter
operations = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = fibonacci(n - 1)
    seq.append(seq[-1] + (seq[-2] if len(seq) > 1 else 1))
    return seq

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    global operations
    operations += 1
    print(message + ",", name)

def show_profile(name, course="Python"):
    print("Name:", name, "| Course:", course)

while True:
    print("\n1.Fibonacci 2.Factorial 3.List sum/search 4.Function arguments/scope")
    print("5.Data pipeline 0.Exit")
    try:
        choice = int(input("Choice: "))
    except ValueError:
        print("Enter a number.")
        continue

    if choice == 1:
        n = int(input("Number of terms: "))
        if n < 0 or n > 30:
            print("Enter a value from 0 to 30.")
        else:
            print("Fibonacci:", fibonacci(n))
    elif choice == 2:
        n = int(input("Non-negative number: "))
        if n < 0 or n > 900:
            print("Enter a value from 0 to 900.")
        else:
            print("Factorial:", factorial(n))
    elif choice == 3:
        values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
        print("Sorted list:", values)
        print("Recursive sum:", recursive_sum(values))
        target = int(input("Value to search: "))
        print("Index:", recursive_binary_search(values, target))
    elif choice == 4:
        greet()
        greet("Ujjwal", message="Hello")
        show_profile("Ujjwal", course="AIML")
        print("Global operation count:", operations)
    elif choice == 5:
        values = list(map(int, input("Enter numbers separated by spaces: ").split()))
        non_negative = list(filter(lambda x: x >= 0, values))
        evens = list(filter(lambda x: x % 2 == 0, non_negative))
        discounted = list(map(lambda x: round(x * 0.90, 2), evens))
        squared = list(map(lambda x: x ** 2, evens))
        print("After removing negatives:", non_negative)
        print("Even numbers:", evens)
        print("10% discounted values:", discounted)
        print("Squared values:", squared)
    elif choice == 0:
        break
    else:
        print("Invalid choice.")
