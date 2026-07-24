import hashlib
import json
import os

file_path = "sample_files/test.txt"
database_file = "database/hash_db.json"


# Read File
with open(file_path, "rb") as file:
    data = file.read()

# Generate Current Hash
current_hash = hashlib.sha256(data).hexdigest()

# First Run
if not os.path.exists(database_file):

    hash_database = {
        file_path: current_hash
    }

    with open(database_file, "w") as db:
        json.dump(hash_database, db, indent=4)

    print("✅ Hash stored successfully!")
    print("Run the program again to verify integrity.")

# Compare Hashes
else:

    with open(database_file, "r") as db:
        hash_database = json.load(db)

    stored_hash = hash_database.get(file_path)

    print("\n------------------------------")
    print("SECURAX FILE INTEGRITY REPORT")
    print("------------------------------")

    if stored_hash == current_hash:
        print("Status : ✅ File is Safe")
    else:
        print("Status : ⚠ WARNING")
        print("The file has been modified!")

        print("\nStored Hash:")
        print(stored_hash)

        print("\nCurrent Hash:")
        print(current_hash)

    print("------------------------------")
