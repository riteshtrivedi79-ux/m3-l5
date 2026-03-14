import random 
while True :
    a=["rock", "paper", "scissor"]
    computer=random.choice(a)
    user=input("enter your move - ").lower()
    print("the computer choosed ", computer)
    if user==computer :
        print("oh no its a tie \n try again")
    elif (user=="rock" and computer=="scissor") or (user=="paper" and computer=="rock") or (user=="scissor" and computer=="paper") :
        print("you won \n try once more")
    elif (computer=="rock" and user=="scissor") or (computer=="paper" and user=="rock") or (computer=="scissor" and user=="paper") :
        print("the computer won \n try again")
    else :
        print("theres an issue \n try again")