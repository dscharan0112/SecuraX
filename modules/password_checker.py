def check_password(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase Check
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase Check
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Digit Check
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add at least one digit.")

    special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>?/"

    if any(char in special_chars for char in password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "score": score,
        "strength": strength,
        "feedback": feedback
    }


if __name__ == "__main__":

    password = input("Enter Password: ")

    result = check_password(password)

    print("\nPassword Strength:", result["strength"])
    print("Score:", result["score"], "/5")

    if result["feedback"]:
        print("\nSuggestions:")
        for item in result["feedback"]:
            print("-", item)