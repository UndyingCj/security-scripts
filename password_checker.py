# password_checker.py
# Checks how strong a password is based on security rules

import re

COMMON_PASSWORDS = ["password", "123456", "qwerty", 
                    "admin", "letmein", "welcome"]

def check_password(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 1
    else:
        feedback.append("[-] Use at least 12 characters")

    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("[-] Add uppercase letters")

    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("[-] Add lowercase letters")

    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("[-] Add numbers")

    if re.search(r'[!@#$%^&*(),.?\":{}|<>]', password):
        score += 1
    else:
        feedback.append("[-] Add special characters (!@#$...)")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("[!] This is a commonly used password!")

    levels = {5: "STRONG", 4: "GOOD", 3: "MODERATE", 
              2: "WEAK", 1: "VERY WEAK", 0: "TERRIBLE"}
    
    print(f"\nPassword: {'*' * len(password)}")
    print(f"Strength: {levels.get(score, 'VERY WEAK')} ({score}/5)")
    if feedback:
        print("\nSuggestions:")
        for f in feedback:
            print(f)

# Test it
check_password("hello")
check_password("MyS3cur3P@ssw0rd!")
