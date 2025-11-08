import os

# def clear_terminal():
#     """Clears the terminal screen based on the operating system."""
#     if os.name == 'nt':
#         os.system('cls')
#     else:
#         os.system('clear')+

def vigenere_encrypt(plaintext, key):
    ciphertext = ""
    key = key.upper()
    key_index = 0
    for char in plaintext:
        if 'A' <= char.upper() <= 'Z':
            shift = ord(key[key_index % len(key)]) - ord('A')
            if char.isupper():
                encrypted_char = chr(((ord(char) - ord('A') + shift) % 26) + ord('A'))
            else:
                encrypted_char = chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
            key_index += 1
        else:
            encrypted_char = char
        ciphertext += encrypted_char
    return ciphertext

def vigenere_decrypt(ciphertext, key):
    plaintext = ""
    key = key.upper()
    key_index = 0
    for char in ciphertext:
        if 'A' <= char.upper() <= 'Z':
            shift = ord(key[key_index % len(key)]) - ord('A')
            if char.isupper():
                decrypted_char = chr(((ord(char) - ord('A') - shift + 26) % 26) + ord('A'))
            else:
                decrypted_char = chr(((ord(char) - ord('a') - shift + 26) % 26) + ord('a'))
            key_index += 1
        else:
            decrypted_char = char
        plaintext += decrypted_char
    return plaintext

def main():
    while True:
        print("\nVigenere Cipher CLI App")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            plaintext = input("Enter the plaintext: ")
            key = input("Enter the key: ")
            encrypted_text = vigenere_encrypt(plaintext, key)
            print(f"Encrypted text: {encrypted_text}")
        elif choice == '2':
            ciphertext = input("Enter the ciphertext: ") 
            key = input("Enter the key: ")
            decrypted_text = vigenere_decrypt(ciphertext, key)
            print(f"Decrypted text: {decrypted_text}")
        elif choice == '3':
            print("Exiting Vigenere Cipher CLI App.")

            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()