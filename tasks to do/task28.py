# 7. Write a function is_palindrome that takes a string and returns True if it reads the same forwards and backwards (ignore spaces and case).
def is_palindrome(text):
    text = text.replace(" ", "").lower()
    if text == text[::-1]:
        return True
    else:
        return False
word = input("Enter a word: ")
print(is_palindrome(word))