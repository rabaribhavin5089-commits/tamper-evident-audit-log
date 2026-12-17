# Tamper-Evident Audit Log Library

## 1. Project Overview

This project is a Python-based Tamper-Evident Audit Log Library.

It records changes in data and detects unauthorized modifications using SHA-256 hashing and hash chaining.

## 2. Features

- Field-level change detection
- Audit record generation
- SHA-256 hash generation
- Hash chaining
- Audit log verification
- Tampering detection
- Automated unit testing

## 3. Project Structure

```text
tamper-evident-audit-log/
│
├── audit_log/
│   ├── __init__.py
│   ├── logger.py
│   ├── hasher.py
│   └── verifier.py
│
├── tests/
│   └── test_audit.py
│
├── example.py
├── DESIGN.md
└── README.md
```

## 4. Technologies Used

- Python
- JSON
- hashlib
- unittest

## 5. How to Run

Run the example:

```bash
py example.py
```

Run automated tests:

```bash
py -m unittest discover -s tests -v
```

## 6. Test Results

All 4 automated tests passed successfully.

- Change detection: Passed
- Hash generation: Passed
- Tampering detection: Passed
- Audit log verification: Passed

## 7. Security

The project uses SHA-256 hashing and hash chaining to detect modifications in audit records.

Note: Hash chaining alone does not prevent an attacker from rewriting the entire chain. Production systems need additional protections such as securely stored keys or externally anchored checkpoints.

## 8. Author

Python Project – Tamper-Evident Audit Log Library