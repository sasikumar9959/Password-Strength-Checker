import re

def check_password_strength(password):

  
    score = 0

  
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    
    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1


    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    weak_patterns = ['password', '1234', 'qwerty', 'admin', 'letmein']
    if any(pattern in password.lower() for pattern in weak_patterns):
        score -= 2 

    if score <= 2:
        return "Weak 🔴 – Vulnerable to attacks"
    elif score <= 4:
        return "Moderate 🟠 – Could be stronger"
    else:
        return "Strong 🟢 – Secure and compliant"


print("🔐 Cybersecurity Password Strength Checker 🔐")
user_password = input("Enter your password to check: ")
result = check_password_strength(user_password)
print(f"\nPassword Strength: {result}")