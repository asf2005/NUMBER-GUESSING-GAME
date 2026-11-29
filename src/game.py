def guess():
    import random
    guess_number = random.randint(1,101)
    chances = 7
    while chances > 0:
        try:
            user_number = int(input("Guess a number between 1 and 100: "))
            if guess_number == user_number:
                print(":) YOU WON!")
                break
            
            elif guess_number > user_number:
                print(">>> Your guess is low.")
                
            elif guess_number < user_number:
                print(">>> Your guess is high.")
    
            chances -= 1
        
        except ValueError:
            print("Plaese enter an integer!")
            
        if chances == 0:
            print(f":( Sorry, you lost. The number was {guess_number}")
    
        