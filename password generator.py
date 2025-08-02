import random
import string

def generate_password():
    print("======= PASSWORD GENERATOR =======")

    while True:
        try:
            length = int(input("Enter desired password length: "))
            if length < 4:
                print("Password length should be at least 4.")
                continue
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        print("\nSelect password complexity:")
        print("1. Letters only (a-zA-Z)")
        print("2. Letters + Numbers (a-zA-Z0-9)")
        print("3. Letters + Numbers + Symbols")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            chars = string.ascii_letters
        elif choice == '2':
            chars = string.ascii_letters + string.digits
        elif choice == '3':
            chars = string.ascii_letters + string.digits + string.punctuation
        else:
            print("Invalid choice.")
            continue

        password = ''.join(random.choice(chars) for _ in range(length))
        print(f"\nYour generated password: {password}")

        again = input("\nGenerate another password? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for using the password generator!")
            break


# Run the password generator
generate_password()
