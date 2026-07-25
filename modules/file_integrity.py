import hashlib
import json
import os

HASH_DB = "database/hash_db.json"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


def check_file_integrity(file_path):

    if not os.path.exists(file_path):
        return {
            "status": "error",
            "message": "File not found."
        }

    current_hash = calculate_hash(file_path)

    if os.path.exists(HASH_DB):

        with open(HASH_DB, "r") as db:
            hash_db = json.load(db)

    else:
        hash_db = {}

    if file_path not in hash_db:

        hash_db[file_path] = current_hash

        with open(HASH_DB, "w") as db:
            json.dump(hash_db, db, indent=4)

        return {
            "status": "new",
            "message": "Hash stored successfully."
        }

    if hash_db[file_path] == current_hash:

        return {
            "status": "safe",
            "message": "File integrity verified."
        }

    return {
        "status": "modified",
        "message": "WARNING! File has been modified."
    }


if __name__ == "__main__":

    file_path = input("Enter file path: ")

    result = check_file_integrity(file_path)

    print("\nStatus :", result["status"])
    print(result["message"])