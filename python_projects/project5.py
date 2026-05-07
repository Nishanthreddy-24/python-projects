import random

words = ["python", "java", "javascript", "sql", "mongodb", "pycharm"]

choosen_word = random.choice(words)
word_display = ['_' for _ in choosen_word]
attempts = 9

print("Welcome guess the word")
while attempts > 0 and '_' in word_display:
    print("\n" + ' '.join(word_display))
    guess = input("guess a letter: ").lower()
    if guess in choosen_word:
        for index, letter in enumerate(choosen_word):
            if letter == guess:
                word_display[index] = guess
    else:
        print("letter is not defined!....")
        attempts -= 1

if '_' not in word_display:
    print("you are wrong word")
    print(" ".join(word_display))
else:
    print("you run out of attempts. The word was: ", choosen_word)