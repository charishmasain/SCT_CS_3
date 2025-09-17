import re

def check_password_strength(password):
    strength_points = 0
    feedback = []

    # Criteria
    if len(password) >= 8:
        strength_points += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        strength_points += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        strength_points += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"\d", password):
        strength_points += 1
    else:
        feedback.append("Add at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength_points += 1
    else:
        feedback.append("Add at least one special character (!@#$ etc.).")

    # Strength levels
    if strength_points == 5:
        strength = "Very Strong"
    elif strength_points == 4:
        strength = "Strong"
    elif strength_points == 3:
        strength = "Medium"
    elif strength_points == 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength, feedback


# Example usage
if __name__ == "__main__":
    pwd = input("Enter your password: ")
    strength, suggestions = check_password_strength(pwd)
    print(f"Password Strength: {strength}")
    if suggestions:
        print("Suggestions to improve:")
        for s in suggestions:
            print("-", s)
