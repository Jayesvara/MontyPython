s = input("Enter string: ")

vowels = 0
consonants = 0

for ch in s:
    if ch in ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']:
        vowels += 1
    elif ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
