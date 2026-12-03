# Problem 1

purchases = [
    ("food", 12.5),
    ("books", 30.0),
    ("food", 7.5),
    ("games", 20.0),
    ("books", 15.0),
]

def total_by_category(purchases):
    by_category = dict()
    for item in purchases:
        by_category[item[0]] = 0
    for item in purchases:
        by_category[item[0]] += item[1]
    return by_category

print(total_by_category(purchases))

#Problem 5

def is_palindrome(s):
    if len(s) == 1 or len(s) == 0:
        return True
    elif len(s) == 2:
        if s[0] == s[1]:
            return True
        else:
            return False
    elif s[0] != s[-1]:
        return False
    else:
        return is_palindrome(s[1:-1])
    
print(is_palindrome("racecar"))