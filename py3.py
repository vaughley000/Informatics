###Calc 1###
""""
input("Enter a number: ")
###Calc 2###
input("Type your name: ")
##Calc 3###
number = input("Enter a number: ")
print(number)
###Calc 4####
userName = input("Type your name: ")
print("Hi " + userName + "!")
####Calc 5####
birth_year = input("Enter your birth year: ")
print(2026 - int(birth_year))
###Calc 9####
birth_year = input("Enter your birth year")
print(2024 - int(birth_year))
###Calc 10###
current_time = int(input("What time is it? "))
while current_time < 11:
    print("Procrastinate")
    current_time = int(input("what time is it?"))
    print("Do the homework")
####Calc 11###
number = int(input("Enter a number: "))
while number > 10:
    print(str(number)+ " is greater than 10")
    break
##Calc 12###
while True:
    user = input("Enter a number: ")
    try:
        user = int(user)
        if user == 10:
            print(str(user)+ "=" + "10")
            break
        elif user > 10:
            print(str(user)+ ">" + "10")
        else:
            print(str(user)+ "<" + "10")

    except:
        print(user + "is not a number")
        """
###Calc 14####
import random
answer = random.randint(1,25)
while True:
    user_guess = input("Enter a random number: ")
    guesses = 0
    try:
        user_guess = int(user_guess)
        if user_guess > answer:
            print("Guess is too high")
            guesses += 1
        elif user_guess < answer:
            print("Guess is too low")
            guesses += 1
        else:
            print("Correct")
            break
    except:
        print(str(user_guess)+ "is not a number")
        
###Calc 15###
""""
import random
animals = ["Dog", "Cat", "Fish"]
print(random.choice(animals))
"""


####Small Program###

import random
python_list = ["Take out the trash", "Sweep", "Mop", "Landry"]
print("List of Chores to do: " + str(python_list))
while len(python_list) != 0:
    current_chore = random.choice(python_list)
    print("This is the chore you have to do: " + str(current_chore))
    python_list.remove(current_chore)
    print("Remaining chores: " + str(python_list))
    
