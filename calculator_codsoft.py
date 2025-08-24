# Welcome message
print("👋 Hello! Welcome to the Simple Calculator.")

# Get the first number from the user
num1 = float(input("👉 Please enter your first number: "))

# Get the second number from the user
num2 = float(input("👉 Great! Now enter your second number: "))

# Ask the user what operation they want to do
print("\n🔢 What would you like to do with these numbers?")
print("Type + for Addition")
print("Type - for Subtraction")
print("Type * for Multiplication")
print("Type / for Division")

# Prompt for operation
operation = input("✍️ Enter your choice (+, -, *, /): ")

# Do the calculation and show the result
if operation == "+":
    answer = num1 + num2
    print(f"\n✅ Your answer: {num1} + {num2} = {answer}")
elif operation == "-":
    answer = num1 - num2
    print(f"\n✅ Your answer: {num1} - {num2} = {answer}")
elif operation == "*":
    answer = num1 * num2
    print(f"\n✅ Your answer: {num1} * {num2} = {answer}")
elif operation == "/":
    if num2 != 0:
        answer = num1 / num2
        print(f"\n✅ Your answer: {num1} / {num2} = {answer}")
    else:
        print("\n⚠️ Oops! You can't divide by zero.")
else:
    print("\n❌ Sorry, that's not a valid operation. Please restart and try again.")

# Goodbye message
print("\n👋 Thanks for using the calculator. Have a great day!")

