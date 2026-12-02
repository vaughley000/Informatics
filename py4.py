###Calc 1###
"""
print("INFO is great".split())
###Calc 2####
user_input = input("Please type a compliment: ")
user_input = user_input.split()
print(user_input)
user_input[3] = "beautiful"
print(user_input)
for word in ["INFO", "is", "cool"]:
    print(word)
###Calc 6###
"""
""""
user_input = input("please type a compliment: ")
user_input = user_input.split()
user_length = len(user_input)
import random
for word in range(user_length):
    if word == "adj":
        adjective = random.choice(["cool", "spiffy", "Neat"])
        user_input[word] = adjective

print(user_input)

user_input = " ".join(user_input)
print(user_input)
"""


###Calc 12###
""""
range(0,10,2) == [0,2,4,6,8]
for number in range(0,10,2):
    print(number)
    """
##Calc 13###

range(5) == [0,1,2,3,4]
for number in range(5):
    print(list(range(5)))

###Calc 14###
user_input = input("Please type a compliment: ")
user_input = user_input.split()
user_length = len(user_input)
for user_ind in range(user_length):
    print(str(user_ind) + " " +user_input[user_ind])

