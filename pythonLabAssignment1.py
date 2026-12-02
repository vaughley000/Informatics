
###Task 1 Python as a Calculator#####

my_number = 20
print(my_number + 81)
print(121 - my_number)
print(5.05 * my_number)
##When using the divison operator the number that is printed becomes a float instead of a whole number
print(2020 / my_number)

###Task 2 Human Debugging ###

credits_to_graduate = 120
current_credits = 30
years_till_graduation =int(credits_to_graduate/current_credits)
print("I have " + (str(years_till_graduation)) + " years until I graduate")

###Task 3 Slice & Dice ######
info_courses = ["INFO-I 210", "INFO-I 211", "INFO-I 308", "INFO-I 422", "INFO-I 555"]
course_digits = [info_courses[0][7:10:1]],[info_courses[1][-3:]],[info_courses[2][7:10:1]],[info_courses[3][7:10:1]],[info_courses[4][-3:]]
print(course_digits)







