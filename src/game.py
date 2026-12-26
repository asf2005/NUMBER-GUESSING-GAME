"""
This is a number-guessing game, which player enters a 
number to find the correct one.

File Name: game.py
Author: Ali Sajjad
"""


import random

def str_game():
    # The game starts here.
    target = random.randint(1, 101)
    max_attempt = 7

    print("Welcome to Number Guessing Game!\n\nI have selected a number between 1 and 100.\nYou have 7 attempts to guess it.")
    
    for attempt in range(1, max_attempt+1):
        try:
            # Handles the usre's input.
            user_input = int(input(f"Attemp {attempt}/7 - Enter your guess: "))
            win = compares_input(target, user_input)
            if win:
                # Success
                print(f":) YOU GUESSED THE CORRECT NUMBER!\nYOU GUESSED IT IN {attempt} ATTEMPT(S)")
                return 
            
        except ValueError:
            print("Plaese enter an integer!")
    # The loop ends without success.
    print(f":( Sorry, you lost. The number was {target}")
    
    
def compares_input(target: int, user_input: int):
    # The logic of comparison happens here.
    if user_input == target:
        # Guess is right.
        return True
    
    elif user_input < target:
        print(">>> Too low, try a higher number.")
        
    elif user_input > target:
        print(">>> Too high, try a lower number.")
    
    return 


