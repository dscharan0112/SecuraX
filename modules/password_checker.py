password = input("Enter your password: ")
score = 0
if len(password) >= 8:
    score += 1
    print("✔ Password length is good")
else:
    print("✘ Password should be at least 8 characters long")

has_upper = False
for ch in password:
    if ch.isupper():
        has_upper = True
        break

if has_upper:
    score += 1
    print("✔ Contains uppercase letter")
else:
    print("✘ Add at least one uppercase letter")
has_lower = False

for ch in password:
    if ch.islower():
        has_lower = True
        break

if has_lower:
    score += 1
    print("✔ Contains lowercase letter")
else:
    print("✘ Add at least one lowercase letter")

has_digit = False
for ch in password:
    if ch.isdigit():
        has_digit = True
        break

if has_digit:
    score += 1
    print("✔ Contains a number")
else:
    print("✘ Add at least one number")

has_special = False
for ch in password:
    if not ch.isalnum():
        has_special = True
        break

if has_special:
    score += 1
    print("✔ Contains a special character")
else:
    print("✘ Add at least one special character")
print("\n-------------------------------")
print("Password Score:", score, "/5")
print("-------------------------------")
print("\n-------------------------------")
print("PASSWORD SECURITY REPORT")
print("-------------------------------")

print("Password Score :", score, "/5")

if score <= 2:
    print("Strength       : 🔴 Weak")
elif score <= 4:
    print("Strength       : 🟡 Medium")
else:
    print("Strength       : 🟢 Strong")

print("-------------------------------")