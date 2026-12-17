
from audit_log.hasher import generate_hash


def verify_audit_log(entries):

    previous_hash = "0" * 64

    for index, entry in enumerate(entries):

        # Step 1: Check previous hash
        if entry.get("previous_hash") != previous_hash:
            return False

        # Step 2: Copy entry
        data_to_verify = dict(entry)

        # Step 3: Get stored current hash
        stored_hash = data_to_verify.pop("current_hash", None)

        # Step 4: Generate hash again
        calculated_hash = generate_hash(data_to_verify)

        # Step 5: Compare hashes
        if stored_hash != calculated_hash:
            return False

        # Step 6: Update previous hash
        previous_hash = stored_hash

    return True
