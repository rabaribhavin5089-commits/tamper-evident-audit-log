
import hashlib
import json


def generate_hash(data):

    # Step 1: Convert dictionary into JSON string
    data_string = json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    )

    # Step 2: Convert string into bytes
    data_bytes = data_string.encode("utf-8")

    # Step 3: Generate SHA-256 hash
    hash_object = hashlib.sha256(data_bytes)

    # Step 4: Convert hash into hexadecimal format
    return hash_object.hexdigest()


def add_hash_to_entry(entry, previous_hash=None):

    # Step 1: Copy audit entry
    hashed_entry = dict(entry)

    # Step 2: Add previous hash
    if previous_hash is None:
        previous_hash = "0" * 64

    hashed_entry["previous_hash"] = previous_hash

    # Step 3: Generate current hash
    hashed_entry["current_hash"] = generate_hash(hashed_entry)

    # Step 4: Return hashed entry
    return hashed_entry
