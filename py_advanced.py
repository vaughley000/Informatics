""""
#### Task 1 ####
num = 8
i = 0
Factorial = 1
while i < num:
    i += 1
    Factorial *= i
print(Factorial)
"""
#### TO DO####
#### Task 2 ####
while True:
    try:
        input_num = input("Enter a number: ")

        if input_num == "Stop":
            print("Program Stopped")
            break

        i = 0
        Factorial = 1

        while i < int(input_num):
            i += 1
            Factorial *= i

        print("The factorial of", input_num, "is", Factorial)
        

    except ValueError:
        print("Please enter a valid number.")
""""
import math
print(math.factorial(10))
#### YOUR CODE BELOW ####
luddy_courses = ["INFO-I 101", "INFO-I 210", "INFO-I 308", "INFO-I 360", "INFO-I 453",
"STAT-S 350",
"CSCI-C 211","CSCI-B 365", "CSCI-C 311","CSCI-C 343","CSCI-B 405",
"ENGR-E 313", "LLLC-Y 101"]
info_courses = []
cs_courses = []
other_courses = []

for course in luddy_courses:
    if course.startswith("INFO"):
        info_courses.append(course)
    elif course.startswith("CSCI"):
        cs_courses.append(course)
    else:
        other_courses.append(course)

print("INFO Courses:", info_courses, "contains:", len(info_courses), "informatics courses")
print("CSCI Courses:", cs_courses, "contains:", len(cs_courses), "computer science courses")
print("Other Courses:", other_courses, "contains:", len(other_courses), "other courses")
"""