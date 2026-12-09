import random

computer_guess =random.randint(0,50)

while True:
    user_guess=int(input("Enter the guessing number :" ))
    
    if(user_guess==computer_guess):
        print("congratulations....you won!! Game over")
        break
    
    elif user_guess>computer_guess:
        print("Too high")
    else:
        print("Too low")