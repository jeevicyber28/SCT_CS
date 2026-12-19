# Password Complexity Checker
import re

COMMON_WEAK_PASSWORDS = frozenset({
    "password", "password1", "password123", "p@ssword1", "p@ssw0rd",
    "12345678", "123456789", "qwerty123", "admin123", "welcome1!",
})


def check_password_strength(password: str):
    """Evaluate password strength across length and character class criteria."""
    if not isinstance(password, str):
        raise TypeError("password must be a string.")

    feedback = []
    strength = 0

    if not password or password.strip() == "":
        feedback.append("Password cannot be empty or whitespace only.")
        return "Weak password.", feedback

    if password.strip().lower() in COMMON_WEAK_PASSWORDS:
        feedback.append("Avoid commonly leaked or easily guessed passwords.")
        return "Weak password.", feedback

    # Check length
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Check for uppercase letters
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Check for lowercase letters
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Check for digits
    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("Add at least one number.")

    # Check for special characters (non-whitespace symbols)
    if re.search(r"[^A-Za-z0-9\s]", password):
        strength += 1
    else:
        feedback.append("Add at least one special character.")

    # Provide overall feedback
    if strength == 5:
        return "Strong password!", feedback
    elif strength >= 3:
        return "Moderate password.", feedback
    else:
        return "Weak password.", feedback

if __name__ == "__main__":
    pwd = input("Enter your password: ")
    result, suggestions = check_password_strength(pwd)
    print(f"Password Strength: {result}")
    if suggestions:
        print("Suggestions:")
        for s in suggestions:
            print(f"- {s}")
