import os
from cryptography.fernet import Fernet


KEY_FILE = "secret.key"


# -----------------------------
# Key Handling
# -----------------------------

def generate_key():
    """Generate a new encryption key and save it."""
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)
    print("✔ New key generated and saved as secret.key")


def load_key():
    """Load the existing key."""
    if not os.path.exists(KEY_FILE):
        print("⚠ No key found. Generating a new one...")
        generate_key()

    with open(KEY_FILE, "rb") as key_file:
        return key_file.read()


# -----------------------------
# Encryption
# -----------------------------

def encrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    if not os.path.exists(filename):
        print("❌ File not found.")
        return

    with open(filename, "rb") as file:
        original_data = file.read()

    encrypted_data = fernet.encrypt(original_data)

    encrypted_filename = filename + ".enc"

    with open(encrypted_filename, "wb") as file:
        file.write(encrypted_data)

    print(f"✔ File encrypted successfully → {encrypted_filename}")


# -----------------------------
# Decryption
# -----------------------------

def decrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    if not os.path.exists(filename):
        print("❌ File not found.")
        return

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    try:
        decrypted_data = fernet.decrypt(encrypted_data)
    except Exception:
        print("❌ Invalid key or corrupted file.")
        return

    decrypted_filename = filename.replace(".enc", "_decrypted.txt")

    with open(decrypted_filename, "wb") as file:
        file.write(decrypted_data)

    print(f"✔ File decrypted successfully → {decrypted_filename}")


# -----------------------------
# Main Menu
# -----------------------------

def main():
    print("\n=== Simple File Encryption Tool ===")
    print("1. Encrypt a file")
    print("2. Decrypt a file")
    print("3. Generate new key")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        filename = input("Enter file name to encrypt: ")
        encrypt_file(filename)

    elif choice == "2":
        filename = input("Enter file name to decrypt: ")
        decrypt_file(filename)

    elif choice == "3":
        generate_key()

    elif choice == "4":
        print("Exiting...")
        return

    else:
        print("Invalid choice.")

    print("\n")
    main()


if __name__ == "__main__":
    main()
