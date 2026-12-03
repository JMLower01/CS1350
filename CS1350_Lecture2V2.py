#### Beginner — Exact Counts

import re

# TODO 1: Match a string that is exactly 5 digits (like a ZIP code)
zips = ["46802", "1234", "123456", "4680A"]
for z in zips:
    match = re.search(r"^\d\d\d\d\d$", z)  
    result = "valid ZIP" if match else "invalid"
    print(f"{z} → {result}")

# TODO 2: Match exactly 2 uppercase letters (state abbreviation)
states = ["IN", "Ca", "NYC", "OH"]
print()
for s in states:
    match = re.search(r"^[A-Z]{2}$", s) 
    result = "valid state" if match else "invalid"
    print(f"{s} → {result}")

#### Intermediate — Phone Number Validator

import re

phones = [
    "555-123-4567",
    "55-123-4567",
    "555-12-4567",
    "555-123-456",
    "555-123-45678",
]

for phone in phones:
    # TODO: Validate format as exactly XXX-XXX-XXXX
    # Use \d{3}, \d{3}, \d{4} with literal dashes and anchors
    match = re.search(r"^\d{3}-\d{3}-\d{4}$", phone)  # Write your pattern here

    if match:
        print(f"{phone} → valid phone number")
    else:
        print(f"{phone} → invalid ")

#### Advanced — Password Strength Rules

import re

def check_password(pwd):
    """
    Rules:
      - Length: 8 to 20 characters → use \w{8,20} with anchors
      - Contains at least one digit → search for \d
      - Contains at least one uppercase → search for [A-Z]
      - Contains at least one lowercase → search for [a-z]
    Return list of failed rules.
    """
    failures = []

    # TODO 1: Check total length is 8-20 word characters
    if not re.search(r"_____________", pwd):
        failures.append("Must be 8-20 alphanumeric/underscore characters")

    # TODO 2: Check for at least one digit
    if not re.search(r"_____________", pwd):
        failures.append("Must contain a digit")

    # TODO 3: Check for at least one uppercase letter
    if not re.search(r"_____________", pwd):
        failures.append("Must contain an uppercase letter")

    # TODO 4: Check for at least one lowercase letter
    if not re.search(r"______________", pwd):
        failures.append("Must contain a lowercase letter")

    return failures

tests = ["short", "alllowercase1", "ALLUPPERCASE1", "NoDigitsHere", "GoodPass1", "Ok1xyzOk1xyz01234567890"]
for pwd in tests:
    issues = check_password(pwd)
    if issues:
        print(f"❌ '{pwd}'")
        for issue in issues:
            print(f"     - {issue}")
    else:
        print(f"✅ '{pwd}'")

