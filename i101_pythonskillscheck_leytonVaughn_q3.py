print("Welcome to my Mad Libs Generator! ")
print("You will be tasked to give a noun, verb, and adjective to complete the Mad Libs Story.")
###This is the first while loop that is just testing wether or not the noun, the verb, and the adjective are more than 3 characters.
while True:
    try:
        ##This is promting the user for a noun
        userNoun = input("What is one noun?: ")
        ##This is giving the length of userNoun a varible
        nounLength = len(userNoun)
        ##If statement that is just checking that what the user Input is longer than 3 characters
        if nounLength < 4:
            print("That was too short! It must be longer than 3 characters")
        else:
            break
    except:
        print("Not a valid Response")
while True:
    try:
        ##This is promting the user for a verb
        userVerb = input("What is one verb?: ")
        ##This is giving the length of userVerb a varible
        verbLength = len(userVerb)
        ##If statement that is just checking that what the user Input is longer than 3 characters
        if verbLength < 4:
            print("That was too short! It must be longer than 3 characters")
        else:
            break
    except:
        print("Not a valid Response")
while True:
    try:
        ##This is promting the user for an adjective
        userAdj = input("What is one Adjective?: ")
        ##This is giving the length of userAdj a varible
        adjLength = len(userAdj)
        ##If statement that is just checking that what the user Input is longer than 3 characters
        if adjLength < 4:
            print("That was too short! It must be longer than 3 characters")
        else:
            print("Here we go!")
            break
    except:
        print("Not a valid Response")
###Lines 45-50 are all just my stoies that I made, and I titled them story1, story2, and story3 for ease. 
story1 = "The " + userAdj + " " + userNoun + " was my favorite place to be! I had so much to " + userVerb + " including new things and new people. This " + userAdj + " " + userNoun + " was so fun to be " + userVerb + " to be at."

story2 = "The " + userAdj + " " + userNoun + " " + userVerb + "  to grab a gorilla by it's butt, tried to move it around, but the big animal didn't want to move much. Until, the" + userAdj + " " + userNoun + " tried to " + userVerb + " but sadly it lost big time. Lesson learned!"

story3 = "I hope the " + userAdj + " " + userNoun + " hasn't " + userVerb + " to touch hot things. When the " + userNoun + " was young and dumb, they did many stupid things icluding touching hot things. The " + userAdj + " " + userNoun + " hasn't gotten much smarter"
##This is so I can import the random class
import random
##I made a list of the 3 stories and put them into one varible
storyList = [story3, story2, story1]
##This while loop is saying as long as the length of the list storyList isn't zero it will keep looping
while len(storyList) != 0:
    ###This gives currentStory a random story from the list using the random class
    currentStory = random.choice(storyList)
    print(currentStory)
    userInput = input("Did you think it was funny? (Y/N): ")
    ##Checking if the user put No into the input
    if userInput == "No":
        print("Ok let's try again!")
        storyList.remove(currentStory)
    ##Checking if the user put Yes into the input
    elif userInput == "Yes":
        break
    ##This else is just to make sure someone didn't put something other than yes or no
    else:
        print("Not a valid response")
##Closing line of my program that just thanks the user for playing
print("Thanks for playing!")

    
    



