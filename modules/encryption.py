from cryptography.fernet import Fernet
import os

key_folder = "keys"
key_file = "keys/secret.key"

os.makedirs(key_folder, exist_ok=True)
if not os.path.exists(key_file):
    key = Fernet.generate_key()

    with open(key_file, "wb") as file:
        file.write(key)
    print("✅ Secret key generated and saved successfully")

with open(key_file, "rb") as file:
    key = file.read()

print("Loaded Key:")
print(key)
cipher = Fernet(key)

print("Cipher object created successfully")

file_path = "sample_files/test.txt"

with open(file_path, "rb") as file:
    original_data = file.read()

print("Original File Data:")
print(original_data)
encrypted_data = cipher.encrypt(original_data)

print("\nEncrypted Data:")
print(encrypted_data)
encrypted_file = "sample_files/test.txt.enc"

with open(encrypted_file, "wb") as file:
    file.write(encrypted_data)

print("\n✅ File encrypted successfully!")
print("Encrypted file saved as:", encrypted_file)

with open(encrypted_file, "rb") as file:
    encrypted_data = file.read()

print("\nEncrypted File Loaded Successfully!")


decrypted_data = cipher.decrypt(encrypted_data)

print("\nDecrypted Data:")
print(decrypted_data)


decrypted_file = "sample_files/decrypted_test.txt"

with open(decrypted_file, "wb") as file:
    file.write(decrypted_data)

print("\n✅ File decrypted successfully!")
print("Decrypted file saved as:", decrypted_file)