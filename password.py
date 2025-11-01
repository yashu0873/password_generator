import random
import string

def generate_password(length):
    if length < 4:
        print("Password length should be at least 4 characters.")
        return None

    # Define character sets
    letters = string.ascii_letters     # A–Z and a–z
    digits = string.digits             # 0–9
    symbols = string.punctuation       # Special characters like !@#$%^&*

    # Ensure at least one of each type
    all_chars = letters + digits + symbols
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest of the password
    password += random.choices(all_chars, k=length - 3)

    # Shuffle the result to avoid predictable pattern
    random.shuffle(password)

    return ''.join(password)


# Ask user for length
try:
    length = int(input("Enter password length: "))
    generated = generate_password(length)
    if generated:
        print("Your generated password is:", generated)
except ValueError:
    print("Please enter a valid number.")
