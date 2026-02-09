#!/usr/bin/env python3
"""
Secure Password Generator
Generates strong random passwords using the secrets module for cryptographic security.
"""

import secrets
import string


def generate_password(length):
    """
    Generate a secure random password with mixed character types.
    
    Args:
        length (int): Desired password length (minimum 8)
    
    Returns:
        str: Generated password containing uppercase, lowercase, digits, and special characters
    """
    # Define character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation
    
    # Combine all character types
    all_characters = uppercase + lowercase + digits + special
    
    # Ensure password contains at least one character from each type
    password = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]
    
    # Fill remaining length with random characters from all types
    password += [secrets.choice(all_characters) for _ in range(length - 4)]
    
    # Shuffle to avoid predictable pattern (first chars always being upper, lower, digit, special)
    secrets.SystemRandom().shuffle(password)
    
    return ''.join(password)


def validate_length(length_input):
    """
    Validate user input for password length.
    
    Args:
        length_input (str): User input string
    
    Returns:
        int: Validated password length
    
    Raises:
        ValueError: If input is invalid
    """
    try:
        length = int(length_input)
        if length < 8:
            raise ValueError("Password length must be at least 8 characters for security.")
        if length > 128:
            raise ValueError("Password length cannot exceed 128 characters.")
        return length
    except ValueError as e:
        if "invalid literal" in str(e):
            raise ValueError("Please enter a valid number.")
        raise


def main():
    """Main function to run the password generator CLI."""
    print("=" * 50)
    print("Secure Password Generator")
    print("=" * 50)
    print()
    
    while True:
        try:
            # Get password length from user
            length_input = input("Enter desired password length (minimum 8): ").strip()
            
            # Validate input
            length = validate_length(length_input)
            
            # Generate password
            password = generate_password(length)
            
            # Display result
            print()
            print("-" * 50)
            print(f"Generated Password: {password}")
            print(f"Length: {len(password)} characters")
            print("-" * 50)
            print()
            
            # Ask if user wants to generate another password
            again = input("Generate another password? (y/n): ").strip().lower()
            if again != 'y':
                print("\nThank you for using Secure Password Generator!")
                break
            print()
            
        except ValueError as e:
            print(f"\nError: {e}")
            print("Please try again.\n")
        except KeyboardInterrupt:
            print("\n\nPassword generation cancelled.")
            break
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            print("Please try again.\n")


if __name__ == "__main__":
    main()
