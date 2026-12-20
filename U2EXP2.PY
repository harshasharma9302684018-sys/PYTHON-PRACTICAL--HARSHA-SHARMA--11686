# Q2.2: Functional Data Pipeline & Recursive Toolkit
# Name: Harsha Sharma
# Enrollment No.: RU-25-11686


# Global variable to count total operations
total_operations = 0


# Function to update global operation counter
def track_operation():
    global total_operations
    total_operations += 1


# ---------------- RECURSIVE FUNCTIONS ----------------

# Recursive Fibonacci function
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Generate Fibonacci sequence
def fibonacci_sequence(n):
    sequence = []

    for i in range(n):
        sequence.append(fibonacci(i))

    return sequence


# Recursive factorial function
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Recursive sum of list elements
def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# Recursive binary search
def binary_search(numbers, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if numbers[mid] == key:
        return mid

    elif key < numbers[mid]:
        return binary_search(numbers, key, low, mid - 1)

    else:
        return binary_search(numbers, key, mid + 1, high)


# ---------------- FUNCTIONS AND SCOPE ----------------

# Default argument demonstration
def calculate_power(base, exponent=2):
    return base ** exponent


# Keyword argument demonstration
def student_details(name, course, year):
    print("\nStudent Details")
    print("Name:", name)
    print("Course:", course)
    print("Year:", year)


# Local and global scope demonstration
def scope_demo():
    local_variable = 100

    print("\nLocal Variable:", local_variable)
    print("Global Operation Count:", total_operations)


# ---------------- DATA TRANSFORMATION PIPELINE ----------------

def data_pipeline(numbers, discount=10):

    # Step 1: Remove negative numbers
    clean_numbers = list(filter(lambda x: x >= 0, numbers))

    # Step 2: Extract even numbers
    even_numbers = list(filter(lambda x: x % 2 == 0, clean_numbers))

    # Step 3: Apply discount
    discounted_values = list(
        map(lambda x: round(x - (x * discount / 100), 2), even_numbers)
    )

    # Step 4: Calculate squares
    squared_values = list(map(lambda x: x ** 2, even_numbers))

    print("\n----- DATA TRANSFORMATION REPORT -----")
    print("Original List:", numbers)
    print("After Removing Negatives:", clean_numbers)
    print("Even Numbers:", even_numbers)
    print("Discounted Values:", discounted_values)
    print("Squared Values:", squared_values)


# ---------------- MAIN MENU ----------------

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Recursive Functions")
    print("2. Function Arguments and Scope")
    print("3. Data Transformation Pipeline")
    print("4. Display Total Operations")
    print("0. Exit")

    choice = input("Enter your choice: ")

    # Recursive functions menu
    if choice == "1":

        while True:
            print("\n----- RECURSIVE TOOLKIT -----")
            print("1. Fibonacci Sequence")
            print("2. Factorial")
            print("3. Recursive List Sum")
            print("4. Recursive Binary Search")
            print("0. Back to Main Menu")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                n = int(input("Enter number of terms: "))

                if n < 0:
                    print("Enter a non-negative number.")
                    continue

                track_operation()
                print("Fibonacci Sequence:", fibonacci_sequence(n))

            elif sub_choice == "2":
                n = int(input("Enter a number: "))

                if n < 0:
                    print("Factorial is not defined for negative numbers.")
                    continue

                track_operation()
                print("Factorial:", factorial(n))

            elif sub_choice == "3":
                numbers = list(map(int, input(
                    "Enter list elements separated by spaces: "
                ).split()))

                track_operation()
                print("Recursive Sum:", recursive_sum(numbers))

            elif sub_choice == "4":
                numbers = list(map(int, input(
                    "Enter sorted list elements separated by spaces: "
                ).split()))

                numbers.sort()

                key = int(input("Enter element to search: "))

                track_operation()
                result = binary_search(numbers, key, 0, len(numbers) - 1)

                if result != -1:
                    print("Element found at index:", result)
                else:
                    print("Element not found.")

            elif sub_choice == "0":
                break

            else:
                print("Invalid choice. Try again.")

    # Function arguments and scope menu
    elif choice == "2":

        print("\n----- FUNCTION ARGUMENTS AND SCOPE -----")
        print("1. Default Arguments")
        print("2. Keyword Arguments")
        print("3. Local and Global Scope")

        sub_choice = input("Enter your choice: ")

        if sub_choice == "1":
            base = int(input("Enter base: "))

            # Exponent is not provided, so default value 2 is used
            track_operation()
            print("Square:", calculate_power(base))

            # Providing both arguments
            exponent = int(input("Enter exponent: "))
            track_operation()
            print("Power:", calculate_power(base, exponent))

        elif sub_choice == "2":
            # Arguments are passed using parameter names
            track_operation()
            student_details(
                year=1,
                name="Harsha Sharma",
                course="B.Tech"
            )

        elif sub_choice == "3":
            local_value = 50
            track_operation()

            scope_demo()
            print("Local Variable in Main Program:", local_value)

        else:
            print("Invalid choice.")

    # Data transformation pipeline
    elif choice == "3":

        numbers = list(map(int, input(
            "Enter numbers separated by spaces: "
        ).split()))

        discount = float(input("Enter discount percentage (default 10): ") or 10)

        if discount < 0 or discount > 100:
            print("Discount must be between 0 and 100.")
            continue

        track_operation()
        data_pipeline(numbers, discount)

    # Display operation count
    elif choice == "4":
        print("\nTotal Operations Executed:", total_operations)

    # Exit
    elif choice == "0":
        print("\nThank you for using the utility!")
        print("Total Operations Executed:", total_operations)
        break

    else:
        print("Invalid choice. Please try again.")