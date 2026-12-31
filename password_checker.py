# ==========================================
# PASSWORD STRENGTH CHECKER
# Developed by Precious
# Python Cybersecurity Project
# ==========================================

import string
import getpass


def check_password_strength(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 12:
        score += 1
    else:
        suggestions.append(
            "Use at least 12 characters."
        )

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append(
            "Add uppercase letters (A-Z)."
        )

    # Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append(
            "Add lowercase letters (a-z)."
        )

    # Check numbers
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append(
            "Include numbers (0-9)."
        )

    # Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append(
            "Include special characters (!@#$%)."
        )

    # Determine password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


def main():

    print("=" * 45)
    print("PASSWORD STRENGTH CHECKER")
    print("Developed by Precious")
    print("=" * 45)

    password = getpass.getpass(
        "\nEnter a password to check: "
    )

    strength, suggestions = check_password_strength(password)

    print("\nPassword Strength:", strength)

    if suggestions:
        print("\nSuggestions to improve your password:")

        for suggestion in suggestions:
            print("-", suggestion)

    else:
        print("\nGreat! Your password meets all five checks.")

    print("\nThank you for using Password Strength Checker!")


if __name__ == "__main__":
    main()
