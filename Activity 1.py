import random
print("lets play a number game \n in this game you have to guess any random number between 1 to 100, and if it is same as the number picked by the computer, you win")
computer=random.randint(1,101)
while True :
    num=int(input("guess the number - "))
    if num > computer :
        print("your number is greater then the number picked \n try again")
    elif num<computer :
        print("your number is smaller than the number pickes \n try again")
    else :
        print("congratulations you guessed the right number!!!! \n the number was - " ,computer)
        break