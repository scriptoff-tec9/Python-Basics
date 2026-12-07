import random
num = random.randint(1,200)
guesses = 5
while guesses > 0:
    try:
        user_guess = int(input("Guess a number from 1 to 200:"))
    except ValueError:
        print("Please enter a valid integer.")
        continue
    if user_guess < 1 or user_guess > 200:
        print("Please enter a number between 1 and 200.")
        continue
    if user_guess == num:
        print("Congratulations, your guess is correct!")
        break
    else:
        guesses -=1
        print(f"tries left: {guesses}")
        if user_guess > num:
            print("Your guess is higher than the number!\n")
        elif user_guess < num:
            print("Your guess is lower than the number!\n")
if guesses == 0:
    print(f"You Lose! The correct number was: {num}")