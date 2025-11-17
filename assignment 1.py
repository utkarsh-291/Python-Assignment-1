# Name: Utkarsh Gupte
# Enrollment No.: 0103CS231441
# Batch: BATCH 6 (Mtf)
# Batch Time: 12:10 pm - 1:50 pm


#1. wap to check whehter a number is positive, negative, or zero

number = float(input("enter a number: "))
if number < 0:
    print(f"{number} is negative")
elif number > 0:
    print(f"{number} is positve")
else:
    print(f"{number} is zero")
    
    
#2. wap to check whehter a number is even or odd

number = int(input("enter a number: "))
if number % 2 == 0:
    print(f"{number} is even")
else: 
    print(f"{number} is odd")
    
    
#3. wap to check if a given year is a leap year or not

year = int(input("enter a year"))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year")


#4. wap to check to find the greatest of two numbers

num1 = int(input("enter first number: "))
num2 = int(input("enter second one: "))
if(num1 > num2): 
    print(f"{num1} is greater")
elif(num2 > num1):
    print(f"{num2} is greater")
else:
    print("both are equal")
    
    
#5. wap to check whether a person is eligivle to vote (age >= 18)

age = int(input("enter age: "))

if age >= 18:
    print("you are eligible to vote")
else:
    print("not eligible")


#6. wap to check whether a given character is vowel or consonant

char = str(input("enter a char: "))
char.lower()
vowels = ['a', 'e', 'i', 'o', 'u']

if char in vowels:
        print(f"{char} is a vowel")
elif ord(char) >= ord('a') and ord(char) <= ord('z'):
    print(f"{char} is a consonant")
else:
    print("{} is not a valid character".format(char))
    
    
#7. wap to check if a number is divisible by 5

number = int(input("enter a number to check divisiblity by 5"))

if number % 10 == 0 or number % 10 == 5:
    print("{} is divisible by 5".format(number))
else:
    print("{} is not divisible by 5".format(number))
    
    
#8. wap to determine whether a given number is a single-digit, two- digit or more than two digit number

number = int(input("Enter a number to count digits"))

numberCopy = number
zeroHua1 = int(numberCopy / 10)
numberCopy = zeroHua1
zeroHua2 = int(numberCopy / 10)

if zeroHua1 == 0:
    print(f"{number} is a single digit number")
elif zeroHua2 == 0:
    print(f"{number} is a two digit number")
    
else:
    print(f"{number} is a more than two digit number")
    
    
#9. wap to check whehter a student has passed or failed(passing marks = 40)

marks = int(input("enter marks: "))

if marks >= 40 and marks <= 100:
    print("passed")
elif marks < 40 and marks >= 0:
    print("Failed!")
else: 
    print("not valid marks")
    

#10. wap to find whether the entered number is a multiple of both 3 and 7.

num = int(input("enter a number: "))
if num % 3 == 0 and num % 7 == 0:
    print("this is divisible by 3 and 7 both")
else: 
    print("this isn't divisible by 3 and 7 both")
    


# LADDER IF & NESTED IF
#1. wap to find the greatest among three numbers.

num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))
num3 = int(input("enter third number: "))

if num1 > num2 and num1 > num3:
    print(f"{num1} is greatest")
elif num1 > num2 and num1 < num3:
    print(f"{num3} is greatest")
else:
    print(f"{num2} is greatest")


#2. wap to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).

age = int(input("enter your age: "))

if age < 0:
    print("not a valid age")
elif age < 13:
    print("You are a child")
elif age < 20:
    print("You are a teenager")
elif age < 60:
    print("You are an Adult")
else:
    print("Senior")
    

#3. wap to assign grades based on marks:
# 90-100: A,
# 75-89: B,
# 50-74: C,
# 35-49: D,
# <35: Fail.

marks = int(input("enter your marks: "))
if marks < 35:
    print("Fail!")
elif marks < 50:
    print("D")
elif marks < 75:
    print("C")
elif marks < 90:
    print("B")
elif marks <= 100:
    print("A")
else:
    print("not valid marks")
    
    
#4. Wap to check the type of triangle (equilateral, isosceles, or scalene) based on sides.
s1 = float(input("length of the fisrt side: "))
s2 = float(input("length of the second side: "))
s3 = float(input("length of the third side: "))

if s1 > 0 and s2 > 0 and s3 > 0:
    if s1 == s2 == s3:
        print("It is an Equilateral triangle")
    elif s1 == s2 or s2 == s3 or s1 == s3:
        print("It is an Isosceles triangle.")
    else:
        print("It is a Scalene triangle.")
else:
    print("Side lengths must be positive numbers.")
    
    
#5. Wap to check if a character is uppercase, lowercase, digit, or special symbol
char = str(input("enter a character: "))
if char.isupper():
    print(f"'{char}' is an Uppercase letter.")
elif char.islower():
    print(f"'{char}' is a Lowercase letter.")
elif char.isdigit():
    print(f"'{char}' is a Digit.")
else:
    print(f"'{char}' is a Special Symbol.")
    
    
#6. wap to calculate electricity bill based on units:
# Up to 100 units: ₹5 per unit,
# 101–200 units: ₹7 per unit,
# Above 200 units: ₹10 per unit.

unit = int(input("enter units: "))
if unit <= 100:
    bill = unit * 5
elif unit <= 200:
    bill = 100 * 5 + (unit-100)*7
else:
    bill = 100 * 5 + 100 * 8 + (unit - 200) * 10
    
print(f"bill is {bill}")


#7. wap to determine the largest of four numbers using nested if

n1 = float(input("Enter the first number: "))
n2 = float(input("Enter the second number: "))
n3 = float(input("Enter the third number: "))
n4 = float(input("Enter the fourth number: "))

if n1 >= n2 and n1 >= n3 and n1 >= n4:
    largest = n1
elif n2 >= n1 and n2 >= n3 and n2 >= n4:
    largest = n2
elif n3 >= n1 and n3 >= n2 and n3 >= n4:
    largest = n3
else:
    largest = n4

print(f"The largest number is: {largest}")


#8. Wap to check if a given year is a century year and also a leap year

year = int(input("Enter a year: "))

if year % 100 == 0 and year % 400 == 0:
    print(f"{year} is a century year and a leap year.")
elif year % 100 == 0:
    print(f"{year} is a century year but not a leap year.")
elif year % 4 == 0:
    print(f"{year} is not a century year, but it is a leap year.")
else:
    print(f"{year} is neither a century year nor a leap year.")


#9. Wap to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9), Obese (30+).

bmiVal = float(input("enter your bmi value: "))

if bmiVal < 18.5:
    print("you are underweight")
elif bmiVal < 25:
    print("your weight is normal")
elif bmiVal < 30:
    print("you are overweight")
else: 
    print("you are obese")
    
    
#10. wap to display the smallest number among three using nested if

n1 = float(input("Enter the first number: "))
n2 = float(input("Enter the second number: "))
n3 = float(input("Enter the third number: "))

smallest_number = 0
if n1 < n2:
    if n1 < n3:
        smallest_number = n1
    else:
        smallest_number = n3
else: 
    if n2 < n3:
        smallest_number = n2
    else:
        smallest_number = n3
print(f"The smallest number is: {smallest_number}")



# FOR LOOP PROBLEMSSS
#1. wap using a for loop to print all Armstrong numbers between 100 and 999.
#  (Armstrong number: sum of cubes of digits equals the number itself. Example: 153 => 1^3+5^3+3^3 = 153).

for number in range(100, 1000):
    sumOfCubes = 0
    tempNumber = number
    
    while tempNumber > 0:
        digit = tempNumber % 10
        sumOfCubes += digit ** 3
        tempNumber //= 10
    
    if number == sumOfCubes:
        print(number)
        
    
#2. wap to generate and display the first n prime numbers using a for loop.

n = int(input("Enter the number of prime numbers to generate: "))
print(f"The first {n} prime numbers are:")
count = 0
num = 2 

while count < n:
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break  

    if is_prime:
        print(num)
        count += 1
    num += 1 


#3. wap to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10.

print("Numbers from 1 to 500, divisible by 3, with digit sum not exceeding 10:")

for number in range(1, 501):
    if number % 3 == 0:
        sumOfDigits = 0
        tempNumber = number
        
        while tempNumber > 0:
            sumOfDigits += tempNumber % 10
            tempNumber //= 10
        
        if sumOfDigits <= 10:
            print(number)
            
            
#4. wap using a for loop to print a pyramid of stars (*) of height n.

n = int(input("Enter the height of the pyramid: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print("*" * (2 * i - 1))


#5. wap to accept a string and check whether it is a pangram (contains all 26 alphabets at least once) using a for loop.
    
inputString = input("Enter a string to check if it's a pangram: ")

foundAlphabets = set()
sLower = inputString.lower()

for char in sLower:
    if 'a' <= char <= 'z':
        foundAlphabets.add(char)

if len(foundAlphabets) == 26:
    print(f'The string "{inputString}" is a pangram.')
else:
    print(f'The string "{inputString}" is not a pangram.')
    
    
#6. wap using a for loop to print all twin primes between 1 and 100. 
# (Twin primes: pairs of prime numbers with a difference of 2, e.g., (3,5), (11,13)).

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

print("Twin primes between 1 and 100 are:")
for number in range(1, 99):
    if is_prime(number) and is_prime(number + 2):
        print(f"({number}, {number + 2})")
    
    
#7. wap that accepts a number from the user and prints whether it is a 
# Harshad number (number divisible by the sum of its digits) using a for loop.
    
number = int(input("Enter a number to check if it's a Harshad number: "))

isHarshad = False
if number > 0:
    sumOfDigits = 0
    for digit in str(number):
        sumOfDigits += int(digit)
    
    if sumOfDigits != 0 and number % sumOfDigits == 0:
        isHarshad = True

if isHarshad:
    print(f"{number} is a Harshad number.")
else:
    print(f"{number} is not a Harshad number.")
    
    
#8. Write a program to generate Pascal’s Triangle up to n rows using a for loop.

nRows = int(input("Enter the number of rows for Pascal's Triangle: "))
triangle = []
for i in range(nRows):
    row = [1]
    if i > 0:
        lastRow = triangle[i - 1]
        for j in range(len(lastRow) - 1):
            row.append(lastRow[j] + lastRow[j + 1])
        row.append(1)
    triangle.append(row)

maxWidth = len(" ".join([str(item) for item in triangle[-1]]))

print("\nPascal's Triangle:")
for row in triangle:
    print(" ".join([str(item) for item in row]).center(maxWidth))


#9. Write a program using a for loop to display the sum of the series: 12 + 22 + 32 + ... + n2

numTerms = int(input("Enter the value of n: "))
if numTerms <= 0:
    print("Please enter a positive integer.")
else:
    sumOfSeries = 0
    for i in range(1, numTerms + 1):
        sumOfSeries += i * i
    
    print(f"The sum of the series 1^2 + 2^2 + ... + {numTerms}^2 is: {sumOfSeries}")

    
#10. Write a program that accepts a number from the user and prints whether
#  it is a Strong number (sum of factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145
userInput = input("Enter a number: ")
originalNum = int(userInput)

sumOfFactorials = 0
for digitChar in userInput:
    digit = int(digitChar)
    factorial = 1
    if digit > 0:
        for i in range(1, digit + 1):
            factorial *= i
    sumOfFactorials += factorial
    
if sumOfFactorials == originalNum and originalNum != 0:
    print(f"{originalNum} is a Strong number.")
else:
    print(f"{originalNum} is not a Strong number.")
    
    
# WHILE LOOP PBLMS
#11. Write a program using a while loop to find the reverse of a number and 
# check if the reversed number is prime. Example: Input = 73 -> Reverse = 37 -> Prime.

originalNum = int(input("Enter a number: "))

tempNum = originalNum
reversedNum = 0
while tempNum > 0:
    digit = tempNum % 10
    reversedNum = (reversedNum * 10) + digit
    tempNum //= 10

print(f"The reverse of {originalNum} is {reversedNum}.")

isPrime = True
if reversedNum < 2:
    isPrime = False
else:
    for i in range(2, int(reversedNum**0.5) + 1):
        if reversedNum % i == 0:
            isPrime = False
            break

if isPrime:
    print(f"{reversedNum} is a prime number.")
else:
    print(f"{reversedNum} is not a prime number.")
    
    
#12. Write a program that continues to accept numbers from the user until the 
# sum of digits of all numbers entered becomes greater than 100.

print("Enter numbers. Loop will stop when the sum of the digits of all numbers entered exceeds 100.")
totalDigitSum = 0
while totalDigitSum <= 100:
    currentNum = int(input("Enter a number: "))

    tempNum = abs(currentNum)
    currentDigitSum = 0
    
    if tempNum == 0:
        currentDigitSum = 0
    else:
        while tempNum > 0:
            digit = tempNum % 10
            currentDigitSum += digit
            tempNum //= 10
    
    totalDigitSum += currentDigitSum
    print(f"Number: {currentNum}, Sum of its digits: {currentDigitSum}, Total cumulative sum: {totalDigitSum}")
    
    
#13. Write a program using a while loop to check whether a number is a Duck
# number (a number containing zero but not starting with zero, e.g., 202, 12).

userInput = int(input("Enter a number: "))

if userInput <= 0:
    print(f"{userInput} is not a Duck number.")
else:
    originalNum = userInput
    hasZero = False
    
    tempNum = originalNum
    while tempNum > 0:
        if tempNum % 10 == 0:
            hasZero = True
            break
        tempNum //= 10
    
    if hasZero:
        print(f"{originalNum} is a Duck number.")
    else:
        print(f"{originalNum} is not a Duck number.")
        
#14. Write a program using a while loop to accept a number and check if it is 
# a Happy number. (A number is happy if repeatedly replacing it with the sum 
# of squares of its digits eventually reaches 1). Example: 19 is a happy
# number.

num = int(input("Enter a number: "))
original_num = num

seen_numbers = set()
while num != 1 and num not in seen_numbers:
    seen_numbers.add(num)
    sum_of_squares = 0
    
    temp_num = num
    while temp_num > 0:
        digit = temp_num % 10
        sum_of_squares += digit ** 2
        temp_num //= 10
    
    num = sum_of_squares

if num == 1:
    print(f"{original_num} is a Happy number.")
else:
    print(f"{original_num} is not a Happy number.")


#15. Write a program using a while loop to find the largest prime factor of a given number.

num = int(input("Enter a number to find its largest prime factor: "))
originalNum = num

if num < 2:
    print("Please enter an integer greater than 1.")
else:
    largestPrimeFactor = 2
    
    while num % 2 == 0:
        largestPrimeFactor = 2
        num //= 2
    
    divisor = 3
    while divisor * divisor <= num:
        while num % divisor == 0:
            largestPrimeFactor = divisor
            num //= divisor
        divisor += 2

    if num > 2:
        largestPrimeFactor = num

    print(f"The largest prime factor of {originalNum} is {largestPrimeFactor}.")


#16. Write a program to repeatedly accept a string from the user until the string entered is a palindrome.

while True:
    userInput = input("Enter a string (the program will stop when you enter a palindrome): ")
    
    processedString = ""
    for char in userInput:
        if char.isalnum():
            processedString += char.lower()

    reversedString = processedString[::-1]

    if processedString == reversedString:
        print(f"'{userInput}' is a palindrome.")
        break
    else:
        print(f"'{userInput}' is not a palindrome. Please try again.")
        
        
#17. Write a program using a while loop to compute the sum of digits of a number
#  until the result becomes a single-digit number (Digital root).

numStr = input("Enter a number to find its digital root: ")
if not numStr.isdigit():
    print("Invalid input. Please enter a positive integer.")
# ...


#18. Write a program using a while loop to generate the Collatz sequence for a given number. (Rule: If n is even => n/2, if odd => 3n+1. Continue until n=1).

numStr = input("Enter a positive integer to generate its Collatz sequence: ")

originalNum = int(numStr)

print(f"The Collatz sequence for {originalNum} is:")

sequence = []
while n != 1:
    sequence.append(str(n))
    if n % 2 == 0:
        n = n / 2
    else:
        n = 3 * n + 1

sequence.append("1")
print(" -> ".join(sequence))


#19. Write a program using a while loop to accept a number 
# and check whether it is a Kaprekar number. 
# (Kaprekar number: if square of the number can be split into two parts whose sum equals the number. Example: 452=2025 => 20+25=45).

#..

#20. Write a program to simulate an ATM machine using a while loop where a user can:
# Check balance
# Deposit money
# Withdraw money (only if balance is sufficient)
# Exit
# Continue until the user chooses to exit.

balance = 1000.00

while True:
    print("ATM Machine Menu:")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        print(f"Your current balance is: Rs.{balance}")

    elif choice == '2':
        depositAmnt = float(input("Enter amount to deposit: "))
        balance += depositAmnt
        print(f"deposited Rs.{depositAmnt}. New balance: Rs.{balance}")

    elif choice == '3':
        withdrawAmnt = float(input("Enter amount to withdraw: "))
        if withdrawAmnt > balance:
            print(f"Insufficient balance. Your balance is Rs.{balance}.")
        else:
            balance -= withdrawAmnt
            print(f"Rs.{withdrawAmnt} withdrawn. New balance: Rs.{balance}")

    elif choice == '4':
        print("Thank you for using the ATM")
        break
    
    else:
        print("enter a number between 1 and 4.")