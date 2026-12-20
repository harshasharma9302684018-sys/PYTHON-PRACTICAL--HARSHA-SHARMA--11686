
# Name: Harsha Sharma
# Roll No: RU-25-11686
# Unit: 1
# Question: 1.1
# Menu-Driven Number Theory and Pattern Suite

import math

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("0. Exit")

    choice = input("Enter your choice: ")

    # Validate numeric menu choice
    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter a positive number: "))

        if n <= 0:
            print("Please enter a positive number.")
            continue

        # Prime number check
        count = 0
        for i in range(1, n + 1):
            if n % i == 0:
                count += 1

        if count == 2:
            print(n, "is a Prime Number.")
        else:
            print(n, "is not a Prime Number.")

        # Prime factors
        print("Prime Factors:")
        temp = n
        for i in range(2, temp + 1):
            while temp % i == 0:
                print(i, end=" ")
                temp = temp // i
        print()

    elif choice == 2:
        n = int(input("Enter a non-negative number: "))

        if n < 0:
            print("Please enter a non-negative number.")
            continue

        # Armstrong number check
        temp = n
        digits = len(str(n))
        total = 0

        while temp > 0:
            digit = temp % 10
            total = total + digit ** digits
            temp = temp // 10

        if total == n:
            print(n, "is an Armstrong Number.")
        else:
            print(n, "is not an Armstrong Number.")

        # Palindrome check
        reverse = 0
        temp = n

        while temp > 0:
            digit = temp % 10
            reverse = reverse * 10 + digit
            temp = temp // 10

        if reverse == n:
            print(n, "is a Palindrome Number.")
        else:
            print(n, "is not a Palindrome Number.")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        # GCD calculation
        gcd = math.gcd(a, b)

        # LCM calculation using operators
        if gcd != 0:
            lcm = abs(a * b) // gcd
        else:
            lcm = 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number of rows.")
            continue

        # Numeric pyramid using nested loops
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass  # Placeholder for future option
        print("This option will be available in future.")

    elif choice == 0:
        print("Exiting the program. Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
        continue
