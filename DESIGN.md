# Tamper-Evident Audit Log Library

## 1. Project Objective

Build a Python library that records changes in data and detects unauthorized modifications in audit history.

## 2. Data Model

Each audit record contains:

- Record ID
- User ID
- Timestamp
- Field Name
- Old Value
- New Value
- Previous Hash
- Current Hash

## 3. Key Algorithms

- Field-level diff generation
- SHA-256 hash generation
- Hash chaining
- Hash chain verification

## 4. Edge Cases

- No changes in data
- Multiple field changes
- Empty values
- Missing user ID
- Modified audit records
- Deleted audit records

## 5. Error Handling

The library should validate input data and handle invalid records safely.