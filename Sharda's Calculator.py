# Sharda's Calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error! Division by zero."

print("====================================")
print("     Welcome to Sharda's Calculator")
print("====================================\n")

while True:
    print("Select operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

    choice = input("\nEnter choice (1/2/3/4/5): ")

    if choice == '5':
        print("Thank you for using Sharda's Calculator! Goodbye!")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"{num1} + {num2} = {add(num1, num2)}\n")
    elif choice == '2':
        print(f"{num1} - {num2} = {subtract(num1, num2)}\n")
    elif choice == '3':
        print(f"{num1} * {num2} = {multiply(num1, num2)}\n")
    elif choice == '4':
        print(f"{num1} / {num2} = {divide(num1, num2)}\n")
    else:
        print("Invalid Input! Please choose a valid option.\n")
