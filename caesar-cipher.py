"""
Caesar Cipher Encryption/Decryption Tool

Implements the classical Caesar (shift) cipher with a user-defined key,
via an interactive command-line menu.
"""


def menu():
    print("\nSelect an option:")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")


def get_shift():
    """Prompt the user for a shift key between 1 and 25."""
    while True:
        raw = input("Enter shift key (1-25): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= 25:
            return int(raw)
        print("Invalid key. Please enter a whole number between 1 and 25.")


def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def decrypt(text, shift):
    # Decryption is just encryption with the inverse shift.
    return encrypt(text, -shift)


def main():
    while True:
        menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            plaintext = input("Input Plaintext: ")
            shift = get_shift()
            print("Output Ciphertext:", encrypt(plaintext, shift))
        elif choice == "2":
            ciphertext = input("Input Ciphertext: ")
            shift = get_shift()
            print("Output Plaintext:", decrypt(ciphertext, shift))
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Choose from numbers 1-3.")


if __name__ == "__main__":
    main()
