import re

COMMON_PASSWORDS = {
    "password", "123456", "123456789", "qwerty", "abc123",
    "password1", "admin", "letmein", "welcome", "iloveyou"
}

def calculate_score(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 12 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("Avoid common passwords.")

    return score, feedback

def get_strength(score):
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Moderate"
    return "Strong"

def main():
    password = input("Enter a password to evaluate: ")
    score, feedback = calculate_score(password)
    strength = get_strength(score)

    print("\n--- Password Strength Report ---")
    print(f"Strength: {strength}")
    print(f"Score: {score}/6")

    if feedback:
        print("\nRecommendations:")
        for item in feedback:
            print(f"- {item}")
    else:
        print("\nPassword meets strong security requirements.")

if __name__ == "__main__":
    main()
