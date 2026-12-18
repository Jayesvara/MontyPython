label1 = " Game LAB "
label2 = "game lab"

words1 = label1.lower().split()
words2 = label2.lower().split()

is_same = words1 == words2

print("Label 1 word count:", len(words1))
print("Label 2 word count:", len(words2))
print("Match:", is_same)
