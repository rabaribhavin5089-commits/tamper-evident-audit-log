
import unittest

from audit_log.logger import generate_audit_entries
from audit_log.hasher import add_hash_to_entry
from audit_log.verifier import verify_audit_log


class TestAuditLog(unittest.TestCase):

    def setUp(self):
        self.old_data = {
            "name": "Rahul",
            "status": "Pending"
        }

        self.new_data = {
            "name": "Rahul",
            "status": "Approved"
        }

    def test_change_detection(self):
        entries = generate_audit_entries(
            "CASE101",
            "user101",
            self.old_data,
            self.new_data
        )

        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["field"], "status")

    def test_hash_generation(self):
        entry = {
            "record_id": "CASE101",
            "user_id": "user101",
            "field": "status",
            "old_value": "Pending",
            "new_value": "Approved"
        }

        hashed = add_hash_to_entry(entry)

        self.assertEqual(len(hashed["current_hash"]), 64)

    def test_valid_audit_log(self):
        entries = generate_audit_entries(
            "CASE101",
            "user101",
            self.old_data,
            self.new_data
        )

        hashed_entries = []
        previous_hash = None

        for entry in entries:
            hashed = add_hash_to_entry(entry, previous_hash)
            hashed_entries.append(hashed)
            previous_hash = hashed["current_hash"]

        self.assertTrue(verify_audit_log(hashed_entries))

    def test_tampering_detection(self):
        entries = generate_audit_entries(
            "CASE101",
            "user101",
            self.old_data,
            self.new_data
        )

        hashed_entries = []
        previous_hash = None

        for entry in entries:
            hashed = add_hash_to_entry(entry, previous_hash)
            hashed_entries.append(hashed)
            previous_hash = hashed["current_hash"]

        hashed_entries[0]["new_value"] = "Rejected"

        self.assertFalse(verify_audit_log(hashed_entries))


if __name__ == "__main__":
    unittest.main()
