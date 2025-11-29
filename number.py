import random
playing= True
number= str(random.randint(0,10))

print("I will generate a number from 0 to 10, you must try and guess the right number!")

while playing:
    guess = input("Enter your guess: ")
    if guess == number:
        print("Your guess was correct!")
        break
    else:
        print("Wrong! Guess again!")
