import random
secret_number = random.randint(1, 100)

print("welcome the Number Guessing Game!")
print("Guess a number between 1 to 100")

attempts = 0

while True:
    guess = int(input("Enter your number: "))
    attempts += 1
    diffrence = abs(secret_number - guess)

    if guess < secret_number:
        print("Try Higher")

    elif guess == secret_number:
        print(f"correct! you guessed in {attempts}attempts")

    else:
        print("Try lower")
    
   
    