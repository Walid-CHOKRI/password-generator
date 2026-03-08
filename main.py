import random
import string


def generate_password(length, use_digits=True, use_symbols=True):
    characters = string.ascii_letters

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    if length < 4:
        return "Password length should be at least 4."

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def main():
    print("=== Password Generator ===")

    try:
        length = int(input("Enter password length: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    digits_choice = input("Include digits? (y/n): ").lower()
    symbols_choice = input("Include symbols? (y/n): ").lower()

    use_digits = digits_choice == 'y'
    use_symbols = symbols_choice == 'y'

    password = generate_password(length, use_digits, use_symbols)
    print(f"Generated password: {password}")


if __name__ == "__main__":
    main()