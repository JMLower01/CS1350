import re

text = "My student ID is s12345 and my room is B204"

# TODO 1: Use re.search to find a single digit anywhere in the text
match = re.search(r"\d", text)
if match:
    print(f"First digit: {match.group()}")
    print(f"Found at position: {match.start()}")

# TODO 2: Search for an uppercase letter followed by a digit (like B2)
match2 = re.search(r"[A-Z][0-9]", text)
if match2:
    print(f"Letter-digit pair: {match2.group()}")
    print(f"Span: {match2.span()}")

# TODO 3: Search for "s" followed by exactly 5 digits (the student ID)
match3 = re.search(r"s\d\d\d\d\d", text)
if match3:
    print(f"Student ID: {match3.group()}")
 
 
    
samples = [
    "Room A3 is open",
    "Call 5551234 now",
    "hello world",
    "ERROR: code 42",
]

for text in samples:
    print(f"\nAnalyzing: '{text}'")

    # TODO 1: Search for an uppercase letter followed by a digit
    # Hint: 
    upper_digit = re.search(r"[A-Z][0-9]", text)
    if upper_digit:
        print(f"  Upper+digit pair: '{upper_digit.group()}' at {upper_digit.span()}")

    # TODO 2: Search for a digit followed by a lowercase letter
    # Hint: 
    digit_lower = re.search(r"[0-9][a-z]", text)
    if digit_lower:
        print(f"  Digit+lower pair: '{digit_lower.group()}' at {digit_lower.span()}")

    # TODO 3: Search for a space followed by a non-space character
    # Hint: 
    space_nonspace = re.search(r"\s\S", text)
    if space_nonspace:
        print(f"  Space boundary at position: {space_nonspace.start()}")

    # TODO 4: Search for any character that is NOT a letter or digit
    # Hint: 
    special = re.search(r"\W", text)
    if special:
        print(f"  Special char: '{special.group()}' at {special.start()}")
    else:
        print(f"  No special characters found")
    
    
