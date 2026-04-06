import random 

computer_choice = random.randint(1, 20)

def questioning():
     return int(input("Enter your Guess: "))

print('''====== Welcome to 'Guess This Number' Game ======
You have 5 attempts to guess the number between 1 and 20.Good luck!
        ''')

for i in range(5):  
    guess = questioning()
    if guess == computer_choice:
        print("Congratulations! You've guessed the correct number.")
        break
    elif guess < computer_choice:
        print("Your guess is too low.")
    elif guess > computer_choice:
        print("Your guess is too high.")

else:
    print(f"Chances got over.The correct number was: {computer_choice}")

input("Press Enter to exit the game.")