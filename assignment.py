#1  Write a program to check whether the given number is in between 1 and 100 or not.

number = int(input("Enter any number: "))

if 1 <= number <= 100:
   print("The given number is in between 1 and 100.")
else:
    print("The given number is not in between 1 and 100.")
    

#2 Check whether the user input number is even or odd and display it to user.

num = int(input("Enter any number: "))

if num%2 == 0: 
    print("The input number is even.")
else:
    print("The input number is odd.")


#3 Write a program that asks the user for a number in the range of 1 to 12. 
#  The program should display the corresponding month, where 1=january, 2=february,3=march,4=april,
#  5=may,6=june,7=july, 8=august,9=september,10=october,11=november,12=december. 
#  The program should display an error message if the user enters a number that is 
#  outside the range of 1 to 12.

user_input = int(input("Enter a number in the range of 1 to 12: "))
month = {1:'jan',2:'feb',3:'march',4:'april',5:'may',6:'june',7:'july',8:'aug',9:'sept',10:'oct',11:'nov',12:'dec'}

if user_input in month:
    print(month[user_input])
else:
    print("Invalid number")


#4  A school has following rules for grading system:
#   a. Below 25 - F
#   b. 25 to 45 - E     
#   c. 45 to 50 - D 
#   d. 50 to 60 - C 
#   e. 60 to 80 - B 
#   f. Above 80 - A
#   Ask user to enter marks and print the corresponding grade.
 
marks = int(input("Enter your marks (0-100) : "))

if marks > 80:
    print("Grade: A")
elif 60 <= marks <= 80:
    print("Grade: B")
elif 50 <= marks <= 60:
    print("Grade: C")
elif 45 <= marks <= 50:
    print("Grade: D")
elif 25 <= marks <= 45:
    print("Grade: E")
else:
    print("Grade: F")


#5 Write a program to check whether a number is divisible by 7 or not.

number = int(input("Enter any number: "))

if number%7 == 0:
    print("The number is divisible by 7.")
else:
    print("The number is not divisible by 7.")


#6 Write a program to accept two numbers and mathematical operators and perform operation accordingly.

num_1 = int(input("Enter any number 'a': "))
num_2 = int(input("Enter any number 'b': "))
operator = input("Enter any operator: ")
op = {"+":num_1+num_2,"-":num_1-num_2}

if operator in op:
    print(op[operator])
else:
    print("Invalid symbol")


#7 Write a Python program to check car loan eligibility: Salary >= 50,000 and Credit Score >= 700: "Eligible"
#  Otherwise: "Not Eligible"

salary = int(input("Enter your salary: "))
credit = int(input("Enter your credit score: "))

if salary >= 50000 and credit >= 700:
    print("Eligible")
else:
    print("Not Eligible")


#8 Write a Python program that takes an integer input n n. From given number, check if it is divisible
#  by both 3 and 5, and print "FizzBuzz" if true. If the number is divisible only by 5, print "Buzz." 
#  If it is divisible only by 3, print "Fizz." Finally, if the number is not divisible by either 3 or 5,
#  print the number itself.

integer = int(input("Enter an integer: "))

if integer%3 == 0 and integer%5 == 0:
    print("FizzBuzz")
elif integer%5 == 0:
    print("Buzz")
elif integer%3 == 0:
    print("Fizz")
else:
    print(f"{integer}")


#9 Write a Python program that takes a character input and checks whether it is a vowel or consonant.

character = input("Enter any character (a-z) : ").lower()

if character in 'aeiou':
    print("It is a vowel.")
else:
    print("It is a consonant.")


#10 Write a Python program to input marks and determine the grade based on the following conditions:
#   90-100: A
#   80-89: B 
#   70-79: C
#   Below 70: Fail

marks = int(input("Enter your marks (0-100) : "))

if 90 <= marks <= 100:
    print("A")
elif 80 <= marks <= 89:
    print("B")
elif 70 <= marks <= 79:
    print("C")
else:
    print("Fail")


#11 Write a Python program to categorize a person’s age:
#   Age < 13: Child
#   13 <= Age <= 19: Teenager
#   Age > 19: Adult

age = int(input("Enter your age: ")) 

if age < 13:
    print("Child")
elif 13 <= age <= 19:
    print("Teenager")
else:
    print("Adult")


#12 Write a Python program to check if a given character is uppercase, lowercase, or a digit.

char = input("Enter a character: ")

if char.isupper():
    print("The given character is uppercase.")
elif char.islower():
    print("The given character is lowercase.")
elif char.isdigit():
    print("The given character is a digit.")
else:
    print("The given character is a speical character.")

 
#13 Write a Python program that takes a color as input ("Red", "Yellow", "Green")
#   and outputs the corresponding action ("Stop", "Get Ready", "Go").

color = input("Enter color: ").lower()

traffic = {
    "red": "Stop",
    "yellow": "Get Ready",
    "green": "Go"
}

if color in traffic:
    print(traffic[color])
else:
    print("Invalid input")


#14 Write a Python program to check eligibility for a job based on age and experience: 
#   Age > 18 and Experience >= 2 years: Eligible Otherwise: Not Eligible

age = int(input("Enter your age: "))
experience = int(input("Enter your experience: "))

if age >18 and experience >= 2:
    print("Eligible")
else:
    print("Not Eligible")


#15 Write a Python program to give advice based on the temperature: Temperature > 30°C: 
#   "It's hot, stay hydrated!" Temperature between 15-30°C: "Enjoy the weather!"
#   Temperature < 15°C: "It's cold, wear warm clothes!"

temp = int(input("Enter the temperature: "))

if temp > 30:
    print("It's hot, stay hydrated!")
elif 15 <= temp <= 30:
    print("Enjoy the weather!")
else:
    print("It's cold, wear warm clothes!")


#16 Write a Python program that takes a menu option ("Pizza", "Burger", "Pasta") and prints its price:
#   Pizza: $10 
#   Burger: $7
#   Pasta: $8

item = input("Enter item: ").lower()

if item == "pizza":
    print("$10")
elif item == "burger":
    print("$7")
elif item == "pasta":
    print("$8")
else:
    print("Item not available")


#17 Write a Python program to select players based on height: 
#   Height >= 6 feet: Selected
#   Height < 6 feet: Not Selected

height = float(input("Enter height in feet: "))

if height >= 6:
    print("Selected")
else:
    print("Not Selected")


#18 Write a Python program to check if a person is eligible to watch a movie based on their age: 
#   Age >= 18: Allowed
#   Age < 18: Not Allowed

age = int(input("Enter age: "))

if age >= 18:
    print("Allowed")
else:
    print("Not Allowed")


#19  Write a Python program to check login credentials:
#    Username: "admin", Password: "password123"
#    If correct, print "Access Granted"; otherwise, print "Access Denied."

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "password123":
    print("Access Granted")
else:
    print("Access Denied")


#20 Write a Python program that takes a month number (1–12) and outputs the corresponding season:
#   12, 1, 2: "Winter"
#   3, 4, 5: "Spring"
#   6, 7, 8: "Summer"
#   9, 10, 11: "Autumn"

month = int(input("Enter month number (1-12): "))

seasons = {
    12: "Winter", 1: "Winter", 2: "Winter",
    3: "Spring", 4: "Spring", 5: "Spring",
    6: "Summer", 7: "Summer", 8: "Summer",
    9: "Autumn", 10: "Autumn", 11: "Autumn"
}

if month in seasons:
    print(seasons[month])
else:
    print("Invalid input")