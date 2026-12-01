print("==============================")
print("     PASSWORD CHECKER")
print("==============================")

password = input("Enter a test password: ")

score = 0
suggestions = []

if len(password) >= 8:
    score += 1
else:
    suggestions.append("Use at least 8 characters.")

if any(c.isupper() for c in password):
    score += 1
else:
    suggestions.append("Add an uppercase letter.")

if any(c.islower() for c in password):
    score += 1
else:
    suggestions.append("Add a lowercase letter.")

if any(c.isdigit() for c in password):
    score += 1
else:
    suggestions.append("Add a number.")

if any(not c.isalnum() for c in password):
    score += 1
else:
    suggestions.append("Add a special character.")

print("\nScore:", score, "/ 5")

if score <= 2:
    print("Password strength: Weak")
elif score <= 4:
    print("Password strength: Medium")
else:
    print("Password strength: Strong")

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print("-", suggestion)

print("==============================")
print("          END")
print("==============================")