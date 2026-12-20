
# Name: Harsha Sharma
# Roll No: RU-25-11686
# Unit: 1
# Question: 1.2
# Text Forensics and Password Policy Auditor

import string

# Accept paragraph and password
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter your candidate password: ")

# 1. Word and sentence count
words = paragraph.split()
word_count = len(words)

sentences = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

# 2. Character breakdown
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

# 3. Find palindrome words
palindrome_words = []

for word in words:
    clean_word = word.strip(string.punctuation)

    if len(clean_word) > 1 and clean_word.lower() == clean_word.lower()[::-1]:
        palindrome_words.append(clean_word)

# 4. Reverse each word
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

# 5. Mask email and phone numbers
masked_text = []

for word in words:
    clean = word.strip(string.punctuation)
    prefix = word[:len(word) - len(word.lstrip(string.punctuation))]
    suffix = word[len(word.rstrip(string.punctuation)):]

    if "@" in clean and "." in clean:
        # Email masking
        name, domain = clean.split("@", 1)
        masked = name[:1] + "*" * max(0, len(name) - 1) + "@" + domain
        masked_text.append(prefix + masked + suffix)

    elif clean.isdigit() and len(clean) >= 10:
        # Phone number masking
        masked = "*" * (len(clean) - 4) + clean[-4:]
        masked_text.append(prefix + masked + suffix)

    else:
        masked_text.append(word)

# 6. Display text report
print("\n========== TEXT FORENSICS REPORT ==========")

print("Total Words:", word_count)
print("Total Sentences:", sentences)

print("\nCharacter Breakdown:")
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

print("\nPalindrome Words:", palindrome_words)
print("Reversed Words:", reversed_words)

print("\nMasked Preview:")
print(" ".join(masked_text))

# 7. Password security checking
print("\n========== PASSWORD SECURITY REPORT ==========")

score = 0

# Rule 1: Length >= 10
if len(password) >= 10:
    print("PASS: Password length is at least 10.")
    score += 1
else:
    print("FAIL: Password must contain at least 10 characters.")

# Rule 2: Mixed uppercase and lowercase
if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("PASS: Contains uppercase and lowercase letters.")
    score += 1
else:
    print("FAIL: Must contain uppercase and lowercase letters.")

# Rule 3: Contains a digit
if any(ch.isdigit() for ch in password):
    print("PASS: Contains a digit.")
    score += 1
else:
    print("FAIL: Must contain at least one digit.")

# Rule 4: Contains a special symbol
if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("PASS: Contains a special symbol.")
    score += 1
else:
    print("FAIL: Must contain a special symbol.")

# Rule 5: No spaces
if not any(ch.isspace() for ch in password):
    print("PASS: Password contains no spaces.")
    score += 1
else:
    print("FAIL: Password must not contain spaces.")

# Final password strength
print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Excellent! Very Strong Password.")
elif score >= 3:
    print("Good! Moderate Password.")
else:
    print("Weak Password. Improve your security.")
