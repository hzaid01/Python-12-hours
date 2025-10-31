import random
import string

def generate_key():
    """Generates a random substitution key."""
    chars = ' ' + string.ascii_letters + string.digits + string.punctuation
    chars = list(chars)
    key = chars.copy()
    random.shuffle(key)
    return chars, key

def encrypt(plain_text, chars, key):
    """Encrypts the plain text using the key."""
    cipher_text = ""
    for letter in plain_text:
        index = chars.index(letter)
        cipher_text += key[index]
    return cipher_text

def decrypt(cipher_text, chars, key):
    """Decrypts the cipher text using the key."""
    plain_text = ""
    for letter in cipher_text:
        index = key.index(letter)
        plain_text += chars[index]
    return plain_text

def main():
    """Main function to run the encryption program."""
    chars, key = generate_key()
    while True:
        print("\n--- Encryption Program ---")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            plain_text = input("Enter the message to encrypt: ")
            cipher_text = encrypt(plain_text, chars, key)
            print(f"\nEncrypted message: {cipher_text}")
        elif choice == '2':
            cipher_text = input("Enter the message to decrypt: ")
            plain_text = decrypt(cipher_text, chars, key)
            print(f"\nDecrypted message: {plain_text}")
        elif choice == '3':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()