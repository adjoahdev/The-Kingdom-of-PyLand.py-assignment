#The Kingdom of PyLand
#Q1 - The Gate of Numbers
def check_even_odd(number):
    if number % 2==0:
        print(number, "is Even")
    else:
        print(number, "is odd")
num = int(input("Enter an integer"))
check_even_odd(num)
#Q2 – The Academy Exam
#this function is to check result.
def check_result(mark):
    if mark >=50:
        print("Pass")
    else:
        print("Fail")
mark = int(input("Enter Your mark(0 - 100):"))
check_result(mark)

#Q3 – The Wizard Grades
# grade calculation.
def calculate_grade(Mark):
    if Mark >=80:
        print("Grade: A")
    elif Mark >=70:
        print("Grade: B")
    elif Mark >=60:
        print("Grade: C")
    elif Mark >=50:
        print("Grade: D")
    else:
        print(" Grade: F")  
Mark =int(input("Enter Your Mark: "))  
calculate_grade(Mark)

#Q4 – The Village of Ages
def age_category(age):
    if age <= 12:
        print("Child")
    elif age <= 19:
        print(" Teenager")
    elif age <= 59:
        print("Adult")
    else:
        print("Senior")  
age = int(input(" Enter Your age: "))  
age_category(age)

#Q5 – The Magic Calculator
# to add
def add(a , b):
    return a + b
# to subtract
def subtract(a , b):
    return a - b
#to divide 
def divide(a , b):
    if b == 0:
        return " cannot divide by zero"
    return a / b
#to multiply
def multiply(a , b):
    return a * b
# ask the user for two numbers
num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
operator = input("Enter operator( +, - , * , /): ")
if operator == "+":
    print(" Answer:" , add(num1, num2))
elif operator == "-":
    print("Answer:", subtract(num1, num2))
elif operator == " /":
    print("Answer:", divide(num1,num2))
elif operator == " * ":
    print("Answer:", multiply(num1, num2))
else:
    print(" failed to fetch operator(invalid operator)")

#Q6 – Guess the Dragon's Secret
def check_guess(secret_number, guess):
    if guess == secret_number:
        print(" Congratulations!, you got it right")
    elif guess > secret_number:
        print(" Too High")
    else:
        print(" Too Low")
secret = 7
guess = int(input("Guess the secret number: "))
check_guess(secret, guess)

#Q7 – The Royal Bank
def deposit(balance, amount):
    return balance + amount 
def withdraw(balance, amount):
    if amount > balance:
        print(" not enough funds")
        return balance
    else:
        return balance - amount
def check_balance(balance):
    print("Current Balance:", balance)
balance =1000
#display menu
print("==Royal Bank==")
print("1. Deposit")
print("2. Withdraw")
print("3. Check Balance")

Choice = input("Choose an option ( 1-3):")
if Choice =="1":
    amount = float(input("Enter deposit amount:"))
    balance = deposit(balance, amount)
    check_balance(balance)

elif Choice =="2":
    amount = float(input("Enter withdrawal amount:"))
    balance = deposit(balance, amount)
    check_balance(balance)

elif Choice=="3":
    check_balance(balance)
else:
    print("Invalid Choice")


#Final Boss
def login(Username, Password):
    if Username == "admin" and Password == "python123":
        print("Login Successful!")
    else:
        print("Access Denied!")
        
 # Ask the user for login details
username = input("Enter Username: ")
password = input("Enter Password: ")
login(username, password)      
