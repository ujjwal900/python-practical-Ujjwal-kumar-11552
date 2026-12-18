# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 1
# Question No: 1.2

# Text forensics and password policy auditor
import re

text = input("Enter a multi-word paragraph: ")
password = input("Enter candidate password: ")

words = text.split()
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]

print("\n===== TEXT REPORT =====")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Characters:", len(text))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", sum(c.isspace() for c in text))

palindromes = []
for word in words:
    clean = re.sub(r"[^A-Za-z0-9]", "", word).lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(word)
print("Palindrome words:", palindromes or "None")
print("Reversed words:", " ".join(word[::-1] for word in words))

def mask_email(match):
    email = match.group(0)
    name, domain = email.split("@", 1)
    masked = name[0] + "*" * max(1, len(name) - 2) + (name[-1] if len(name) > 1 else "")
    return masked + "@" + domain

preview = re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
                 mask_email, text)
def mask_phone(match):
    digits = re.sub(r"\D", "", match.group(0))
    return "*" * max(0, len(digits) - 4) + digits[-4:]
preview = re.sub(r"(?<!\w)\+?\d[\d -]{7,}\d(?!\w)", mask_phone, preview)
print("Masked preview:", preview)

rules = {
    "Length at least 10": len(password) >= 10,
    "Mixed uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": not any(c.isspace() for c in password)
}
score = 0
print("\n===== PASSWORD AUDIT =====")
for rule, passed in rules.items():
    print(("PASS" if passed else "FAIL"), "-", rule)
    score += int(passed)
print("Strength score:", score, "/ 5")
print("Strength:", "Strong" if score == 5 else "Moderate" if score >= 3 else "Weak")
