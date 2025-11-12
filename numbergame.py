import random
playing=True
number=str(random.randint(0,9))
print("I will generate a number from 0 to 9 and you to guess it")
while playing:
    guess=input("Give me your best guess:")
    if number==guess:
        print("You win the game")
        print("The number was:",number)
        break
    else:
        print("Your guess is wrong try again")
        print("The number was:",number)