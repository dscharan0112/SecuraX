from cryptography.fernet import Fernet
import os

KEY_PATH = "keys/secret.key"


def generate_key():
    os.makedirs("keys", exist_ok=True)

    if not os.path.exists(KEY_PATH):
        key = Fernet.generate_key()

        with open(KEY_PATH, "wb") as key_file:
            key_file.write(key)


def load_key():
    with open(KEY_PATH, "rb") as key_file:
        return key_file.read()


def encrypt_file(file_path):

    if not os.path.exists(file_path):
        return {
            "status": "error",
            "message": "File not found."
        }

    generate_key()

    key = load_key()
    cipher = Fernet(key)

    with open(file_path, "rb") as file:
        data = file.read()

    encrypted_data = cipher.encrypt(data)

    encrypted_file = file_path + ".enc"

    with open(encrypted_file, "wb") as file:
        file.write(encrypted_data)

    return {
        "status": "success",
        "message": f"Encrypted file saved as {encrypted_file}"
    }


def decrypt_file(file_path):

    if not os.path.exists(file_path):
        return {
            "status": "error",
            "message": "Encrypted file not found."
        }

    key = load_key()
    cipher = Fernet(key)

    with open(file_path, "rb") as file:
        encrypted_data = file.read()

    try:
        decrypted_data = cipher.decrypt(encrypted_data)

    except Exception:
        return {
            "status": "error",
            "message": "Invalid key or encrypted file."
        }

    output_file = file_path.replace(".enc", "_decrypted.txt")

    with open(output_file, "wb") as file:
        file.write(decrypted_data)

    return {
        "status": "success",
        "message": f"Decrypted file saved as {output_file}"
    }


if __name__ == "__main__":

    print("1. Encrypt File")
    print("2. Decrypt File")

    choice = input("\nChoose option: ")

    path = input("Enter file path: ")

    if choice == "1":
        result = encrypt_file(path)
    elif choice == "2":
        result = decrypt_file(path)
    else:
        result = {
            "status": "error",
            "message": "Invalid option selected."
        }

    print("\n" + result["message"])