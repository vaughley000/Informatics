####Calculation 1 #####
len("chase")
#####Calcullation 2 #####
print(len("chase"))
day = "Thursday"
###Calculation 3 #####
print(len("Katie"))
####Calculation 4#####
print(len("Katie Chase Logan!"))
#####Calculation 5 #####
print(len(day))
#given a string "Informatics!"
#####Calculation 6#####
print("Informatics!"[0])
#####Calculation 7 ####
print("Informatics!"[4])
####Calculation 8 ####
print("Informatics!"[11])
print(len("Informatics!"))
####Calculation 9 ####
print("Indiana!"[7])
#####Calculation 10######
print("Indiana!"[-1])
course = "INFO-I 101"
####Calculation 11 #####
print(course[0:4:1])
####Calculation 12 #####
print(course [0:4])
####Calculation 13 #####
print(course[2:8:2])
####Calculation 14#####
print(course[-7:-9:-1])
#####Calculation 15####
print(course[9:6:-1])
####Calculation 16####
print(course[-10:-6:1])
####Calculation 17####
names = ["Logan", "Chase", "Katie"]
print(names[0])
print(names[1])
print(names[2])
####Calculation 18 #####
names = ["Logan", "Chase", "Katie"]
names[0] = "Ashlee"
print(names)
####Calculation 19#####
names = ["Logan", "Chase", "Katie"]
names.append("Ashlee")
print(names)
names.remove("Logan")
print(names)
superheroes = ["Batman", "Iron Man", "Spiderman"]
###Calculation 20 ####
superheroes[1] = "Wonder Woman"
####Calculation 21 ####
superheroes.append("Super Man")
#####Calculation 22#####
superheroes.remove("Spiderman")
print(superheroes)
####Calculation 23 #####
if 5 == 5:
    print("Looks like 5 equals itself")
###Calculation 24 ####
print(superheroes[0] == "Superman")
###Calculation 25####
if 4>5:
    print("This text will never show")
###Calculation 26 ####
if "i101" != "i201":
    print("i101 does not equal i201")
###Calculation 27 ####
x = 5
y = 10
if x < y:
    print("x is less than y")
x = 50
y = 150
z = 200
####Calculation 28######
if x<=y:
    print("X is less than y")
####Calculation 29#####
if y>=x:
    print(z)
###Calculation 30####
if z == (x+y):
    print(str(z) + " is the sum of " + str(x+y))
x = 5
y = 6
####Calculation 31 #####
if x < 10 and y < 10:
    print("Both numbers are less than 10")
###Calculation 32 ####
if x<10 and y < 10:
    print("One or both numbers are less than 10")
charCount = len("I learned a lot of Python")
###Calculation 33 ####
if charCount > 10:
    print("There are more than 10 characters")
else:
    print("There are less than 10 characters")
charCount = len("This is shorter")
###Calculation 34 #####
if charCount > 15:
    print("There are more than 15 characters")
elif charCount >= 10 and charCount <= 15:
    print("There are between 10 and 15 characters")
else:
    print("There are less than 10 characters")

Name = "Leyton Ellis Vaughn"
####Calculation 35 #####
charCount = len(Name)
if charCount < 20:
    print("The name " + Name + " is less than 20 characters")
elif charCount > 20 and charCount < 30:
    print("The name " + Name + " is between 20 and 30 characters")
else:
    print("The name " + Name + "is greater than 30 characters")
