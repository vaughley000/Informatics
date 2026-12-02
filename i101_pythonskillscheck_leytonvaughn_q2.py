
# Attestation
# You certify that the below work is entirely your own without using prohibited
# yes I do!
# FIRST LAST (USERNAME)
# MM-DD-YYYY
##Leyton Vaughn
##11-17-2026
print("Welcome to the Simple Calculator !")
# This just is the first print statement that welcomes the user to the calculator
num1 = int(input("Enter the first number : "))
num2 = int(input("Enter the second number : "))
# This is where the user inputs the two numbers that they want to perform the operation on
print ("Select an operation :")
print ("1) Addition (+)")
print ("2) Subtraction ( -)")
print ("3) Multiplication (*)")
print ("4) Division (/)")
operation = input("Enter the operation (1 , 2 , 3 , or 4): ")
# This is where the user selects the operation that they want to perform on the two numbers, but it is strings not integers.
if operation == "1":
    result = num1 + num2
    print("The result of " + str(num1) + " + " + str(num2) + " is : " + str(result))
# This is where the user selects the operation that they want to perform on the two numbers, but it is strings not integers. Because when we use inputs they are strings and not integers. So we have to convert them to integers using the int() function at the top.
elif operation == "2":
    result = num1 - num2
    print("The result of " + str(num1) + " - " + str(num2) + " is : " + str(result))
# This is the same code as line 21 however it is for subtraction instead of addition.
elif operation == "3":
    result = num1 * num2
    print("The result of " + str(num1) + " * " + str(num2) + " is : " + str(result))
#This is the same code as line 21 however it is for multiplication instead of addition. It will multiply the two numbers that the user inputs and then print the result.
elif operation == "4":
    #This is asking the computer if the second number is equal to zero. If it is then it will print an error message saying that you cannot divide by zero. If it is not then it will perform the division operation and print the result.
    result = num1 / num2
    if num2 == 0 or num1 == 0:
        print("Error: Cannot divide by zero.")
        #This is the error message that will be printed if the second number is equal to zero
    else:
        print("The result of " + str(num1) + " / " + str(num2) + " is : " + str(result))
        #This will print the result of the division code as long as the second number is not equal to zero.
else:
    print("Invalid operation selected.")
    #This segment of code is used if the user puts someting other than 1, 2 ,3 or 4 for the operator question. 
    


