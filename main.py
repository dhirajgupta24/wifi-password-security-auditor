import re

print("===================================")
print(" WiFi Password Security Auditor ")
print("===================================")

password = input("Enter WiFi Password: ")

score = 0

# Password length check
if len(password) >= 8:
    score += 1
    print("✔ Good Length")
else:
    print("✘ Password should be at least 8 characters")

# Uppercase check
if re.search("[A-Z]", password):
    score += 1
    print("✔ Uppercase Letter Found")
else:
    print("✘ Add at least one uppercase letter")

# Lowercase check
if re.search("[a-z]", password):
    score += 1
    print("✔ Lowercase Letter Found")
else:
    print("✘ Add at least one lowercase letter")

# Number check
if re.search("[0-9]", password):
    score += 1
    print("✔ Number Found")
else:
    print("✘ Add at least one number")

# Special character check
if re.search("[@#$%^&*!]", password):
    score += 1
    print("✔ Special Character Found")
else:
    print("✘ Add at least one special character")

print("\n===================================")
print("Password Security Score:", score, "/5")

# Final strength result
if score <= 2:
    print("Password Strength: WEAK")

elif score <= 4:
    print("Password Strength: MEDIUM")

else:
    print("Password Strength: STRONG")

print("===================================")