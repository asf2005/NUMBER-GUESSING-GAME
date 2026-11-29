def guess():
    import random
    guess_number = random.randint(1,101)
    chances = 1
    print("Welcome to Number Guessing Game!\n\nI have selected a number between 1 and 100.\nYou have 7 attempts to guess it.")
    while chances <= 7:
        try:
            user_number = int(input(f"Attemp {chances}/7 - Enter your guess: "))
            if 101> user_number > 0:
                if guess_number == user_number:
                    print(f":) YOU GUESSED THE CORRECT NUMBER!\nYOU GUESSED IT IN {chances} ATTEMPT(S)")
                    break
                
                elif guess_number > user_number and chances < 7:
                    print(">>> Too low, try a higher number.")
                    
                elif guess_number < user_number and chances < 7:
                    print(">>> Too high, try a lower number.")
        
                chances += 1
            else:
                print("Please enter a number between 1 and 100.")
        except ValueError:
            print("Plaese enter an integer!")
            
        if chances > 7:
            print(f":( Sorry, you lost. The number was {guess_number}")
    
        