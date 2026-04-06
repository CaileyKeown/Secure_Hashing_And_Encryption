import hashlib

# LOGIN SECTION

users = {
    "admin": {"password": "1234", "role": "admin"},
    "user": {"password": "abcd", "role": "user"}
}

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username]["password"] == password:
        print("Login successful!")
        return users[username]["role"]
    else:
        print("Login failed.")
        return None



# SHA-256 HASH FUNCTION

def hash_text():
    text = input("Enter text to hash: ")
    result = hashlib.sha256(text.encode()).hexdigest()
    print("SHA-256 Hash:", result)



# CAESAR CIPHER

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


def cipher_menu():
    text = input("Enter message: ").lower()
    shift = int(input("Enter shift amount: "))

    encrypted = caesar_encrypt(text, shift)
    print("Encrypted:", encrypted)

    decrypted = caesar_decrypt(encrypted, shift)
    print("Decrypted:", decrypted)


# MAIN

def main():
    role = login()

    if role is None:
        return

    print("\nOptions:")
    print("1. Hash Text (SHA-256)")
    print("2. Caesar Cipher")

    if role == "admin":
        print("3. Admin Only Option")

    choice = input("Choose option: ")

    if choice == "1":
        hash_text()
    elif choice == "2":
        cipher_menu()
    elif choice == "3" and role == "admin":
        print("Admin access granted!")
    else:
        print("Invalid choice")


main()