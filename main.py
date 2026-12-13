
import mymath

print("----- PYTHON MATH MODULE -----")
print("1. Factorial:")
print("2. Check Prime:")
print("3. Reverse Number:")
print("4. Exit")

while True:
    choice = input("Enter your choice: ")

    if choice == '1':
        n = int(input("Enter a number: "))
        print("Factorial:", mymath.factorial(n))

    elif choice == '2':
        n = int(input("Enter a number: "))
        if mymath.is_prime(n):
            print("It is a Prime Number")
        else:
            print("It is not a Prime Number")

    elif choice == '3':
        n = int(input("Enter a number: "))
        print("Reversed Number:", mymath.reverse_number(n))

    elif choice == '4':
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
