# 6. Write a function count_vowels that takes a string and returns the number of vowels (a, e, i, o, u) in it. Ignore case.
def count_vowels(text):
    count = 0
    for char in text.lower():
        if char in "aeiou":
            count += 1
    return count
word = input("Enter a word: ")
print(count_vowels(word))