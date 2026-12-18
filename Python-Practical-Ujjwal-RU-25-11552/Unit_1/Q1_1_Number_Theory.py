# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 1
# Question No: 1.1

# Menu-driven number theory and pattern suite
while True:
    print("\n1.Prime & factors  2.Armstrong & palindrome  3.GCD & LCM")
    print("4.Numeric pyramid  5.Future option  0.Exit")
    try:
        choice = int(input("Choice: "))
    except ValueError:
        print("Enter a valid integer.")
        continue

    if choice == 1:
        try:
            n = int(input("Enter positive integer: "))
        except ValueError:
            print("Invalid integer.")
            continue
        prime = n > 1
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                prime = False
                break
        print("Prime" if prime else "Not prime")
        print("Prime factors:", end=" ")
        temp, factor = n, 2
        if temp > 1:
            while factor <= temp:
                while temp % factor == 0:
                    print(factor, end=" ")
                    temp //= factor
                factor += 1
            print()
        else:
            print("Not defined for numbers below 2.")
    elif choice == 2:
        try:
            n = int(input("Enter non-negative integer: "))
        except ValueError:
            print("Invalid integer.")
            continue
        if n < 0:
            print("Enter a non-negative integer.")
            continue
        digits = str(n)
        armstrong = sum(int(d) ** len(digits) for d in digits) == n
        print("Armstrong" if armstrong else "Not Armstrong")
        print("Palindrome" if digits == digits[::-1] else "Not palindrome")
    elif choice == 3:
        try:
            a = int(input("First integer: "))
            b = int(input("Second integer: "))
        except ValueError:
            print("Invalid integer.")
            continue
        x, y = abs(a), abs(b)
        while y:
            x, y = y, x % y
        gcd = x
        lcm = 0 if a == 0 or b == 0 else abs(a * b) // gcd
        print("GCD =", gcd, "LCM =", lcm)
    elif choice == 4:
        try:
            rows = int(input("Rows (1-20): "))
        except ValueError:
            print("Invalid number.")
            continue
        if not 1 <= rows <= 20:
            print("Rows must be from 1 to 20.")
            continue
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    elif choice == 5:
        pass
    elif choice == 0:
        print("Program exited.")
        break
    else:
        print("Invalid menu choice.")
        continue
