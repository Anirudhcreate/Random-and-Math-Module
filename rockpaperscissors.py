import random
playing= True
options = ["paper", "rock" , "scissors"]
uc=str(input("Enter your choice: "))
cc= random.choice(options)
print("Computer's choice: " , cc)
print("Your choice: " , uc)


if uc==cc:
    print("Its a tie!")
    
elif uc=="paper" and cc=="rock":
    print("You win!")
    
elif uc=="rock" and cc=="scissors":
    print("You win")
   
elif uc=="scissors" and cc == "paper":
    print("You win!")
    
else:
    print("You lose!")
    
