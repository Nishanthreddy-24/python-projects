import string
txt = input("Enter a sentence: ").lower()
words = txt.split()
word_Count = len(words)

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print("Total words: ", word_Count)
print("word_frequency: ", frequency)