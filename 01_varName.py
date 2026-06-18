import keyword
import string

name = input("Enter var name: ")

reserved = keyword.kwlist

if (
    name in reserved or
    name[0].isdigit() or
    any(ch.isupper() for ch in name) or
    "__" in name or
    any(ch in string.punctuation.replace("_", "") for ch in name) or
    " " in name
):
    print(name, " => False")
else:
    print(name, " => True")