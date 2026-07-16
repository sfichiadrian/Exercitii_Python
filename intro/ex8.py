def palindrome(n):
    text = str(n)
    if text == text[::-1]:
        return True
    else:
        return False