
from datetime import datetime, timezone


def generate_audit_entries(record_id, user_id, old_data, new_data):

    # Step 1: Validate input
    if not isinstance(record_id, str) or not record_id.strip():
        raise ValueError("Record ID is required")

    if not isinstance(user_id, str) or not user_id.strip():
        raise ValueError("User ID is required")

    if not isinstance(old_data, dict) or not isinstance(new_data, dict):
        raise TypeError("Old and new data must be dictionaries")

    # Step 2: Create timestamp
    timestamp = datetime.now(timezone.utc).isoformat()

    # Step 3: Find all field names
    all_fields = sorted(set(old_data) | set(new_data))

    # Step 4: Create empty audit log
    audit_entries = []

    # Step 5: Compare old and new values
    for field in all_fields:

        old_exists = field in old_data
        new_exists = field in new_data

        old_value = old_data.get(field)
        new_value = new_data.get(field)

        # Skip fields that have not changed
        if old_exists and new_exists and old_value == new_value:
            continue

        # Identify the type of change
        if not old_exists:
            change_type = "added"
        elif not new_exists:
            change_type = "removed"
        else:
            change_type = "updated"

        # Step 6: Create audit entry
        entry = {
            "record_id": record_id,
            "user_id": user_id,
            "timestamp": timestamp,
            "field": field,
            "change_type": change_type,
            "old_value": old_value,
            "new_value": new_value
        }

        audit_entries.append(entry)

    # Step 7: Return all audit entries
    return audit_entries
