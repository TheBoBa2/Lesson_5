import string

text = input("Enter hashtag: ")

for ch in string.punctuation:
    text = text.replace(ch, " ")

words = text.split()

result = "#"

for w in words:
    if w:
        result += w.capitalize()

result = result[:140]

print(result)