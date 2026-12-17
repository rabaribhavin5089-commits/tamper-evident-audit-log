
from audit_log.logger import generate_audit_entries

old_data = {
    "name": "Rahul",
    "status": "Pending",
    "amount": 5000
}

new_data = {
    "name": "Rahul",
    "status": "Approved",
    "amount": 7000
}

entries = generate_audit_entries(
    "CASE101",
    "user101",
    old_data,
    new_data
)

print("\n========== AUDIT LOG ==========\n")

for entry in entries:
    print("Record ID  :", entry["record_id"])
    print("User ID    :", entry["user_id"])
    print("Timestamp  :", entry["timestamp"])
    print("Field      :", entry["field"])
    print("Change Type:", entry["change_type"])
    print("Old Value  :", entry["old_value"])
    print("New Value  :", entry["new_value"])
    print("-------------------------------")

print("\n======= AUDIT LOG COMPLETE =======")


from audit_log.hasher import add_hash_to_entry 

previous_hash = None

print("\n========== HASH GENERATION ==========\n")

for entry in entries:

    hashed_entry = add_hash_to_entry(
        entry,
        previous_hash
    )

    print("Field       :", hashed_entry["field"])
    print("Previous Hash:", hashed_entry["previous_hash"])
    print("Current Hash :", hashed_entry["current_hash"])
    print("------------------------------------")

    previous_hash = hashed_entry["current_hash"]

    from audit_log.verifier import verify_audit_log

    hashed_entries = []

    print("\n========== VERIFICATION ==========")

is_valid = verify_audit_log(hashed_entries)

if is_valid:
    print("Audit Log: VALID")
    print("Tampering: NOT DETECTED")
else:
    print("Audit Log: INVALID")
    print("Tampering: DETECTED")

