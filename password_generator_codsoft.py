import random
import string

# Welcome message
print("👋 Hello! Welcome to the Super Simple Password Generator.")

# Ask user for desired password length
while True:
    length = input("🔢 How many characters do you want in your password? Type a number (e.g., 8, 12, 16): ")
    if length.isdigit() and int(length) > 0:
        length = int(length)
        break
    else:
        print("⚠️ Please enter a valid positive number.")

# Let the user know what's included
print("\n🛠️ Building your password with:")
print("- Uppercase letters (A-Z)")
print("- Lowercase letters (a-z)")
print("- Numbers (0-9)")
print("- Symbols (!@#$%^&*)")

# Put together all possible characters
all_characters = string.ascii_letters + string.digits + string.punctuation

# Create the password
password = ''.join(random.choice(all_characters) for _ in range(length))

# Show the result
print(f"\n✅ Here is your strong password: {password}")

# Friendly goodbye
print("\n🔏 Remember: Keep your password safe and don't share it with anyone!")
print("👋 Thanks for using the password generator. Have a secure day!")
