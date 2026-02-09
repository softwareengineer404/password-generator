#!/usr/bin/env python3
"""Demo script to show password generator examples"""

from password_generator import generate_password

print("=" * 50)
print("Secure Password Generator - Example Output")
print("=" * 50)
print()

# Generate passwords of different lengths
lengths = [8, 12, 16, 20]

for length in lengths:
    password = generate_password(length)
    print(f"Length {length:2d}: {password}")

print()
print("Each password contains:")
print("  ✓ Uppercase letters (A-Z)")
print("  ✓ Lowercase letters (a-z)")
print("  ✓ Numbers (0-9)")
print("  ✓ Special characters (!@#$%^&*...)")
print()
print("Generated using Python's 'secrets' module")
print("for cryptographically strong randomness.")
