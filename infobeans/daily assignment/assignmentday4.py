'''1. Smart Voting & ID Verification System
   A government system verifies whether a citizen can vote and whether they have a valid ID.

* If age ≥ 18 → Eligible to vote
* If ID proof is available → Allowed inside booth

Input:
Enter age: 22
Do you have ID (yes/no): yes

Output:
Eligible to vote
Allowed inside booth'''


try:
    age = int(input("Enter age: "))
    id_proof = input("Do you have ID (yes/no): ")

    if age >= 18:
        print("Eligible to vote")

    if id_proof == "yes":
        print("Allowed inside booth")

except Exception as e:
    print(e)

'''2. Student Performance Analyzer
   A school wants to evaluate students based on marks.

* If marks ≥ 40 → Pass
* If marks ≥ 75 → Distinction

Input:
Enter marks: 80

Output:
Pass
Distinction'''



try:
    marks = float(input("Enter marks: "))

    if marks >= 40:
        print("Pass")

    if marks >= 75:
        print("Distinction")

except Exception as e:
    print(e)

'''3. E-Commerce Offer Engine
   An online store provides multiple offers independently:

* If cart value ≥ 500 → Free delivery
* If cart value ≥ 1000 → 10% discount coupon

Input:
Enter cart value: 1200

Output:
Free delivery applied
Discount coupon unlocked'''



try:
    cart = float(input("Enter cart value: "))

    if cart >= 500:
        print("Free delivery applied")

    if cart >= 1000:
        print("Discount coupon unlocked")

except Exception as e:
    print(e)


'''4. Gym Membership Eligibility Checker
   A gym checks multiple conditions:

* If age ≥ 18 → Allowed for gym
* If BMI > 25 → Suggest weight loss program

Input:
Enter age: 25
Enter BMI: 27

Output:
Gym access granted
Enroll in weight loss program'''



try:
    age = int(input("Enter age: "))
    bmi = float(input("Enter BMI: "))

    if age >= 18:
        print("Gym access granted")

    if bmi > 25:
        print("Enroll in weight loss program")

except Exception as e:
    print(e)

'''5. Banking Security System
   A bank validates login attempt:

* If username is "admin" → Valid user
* If password length ≥ 8 → Strong password

Input:
Enter username: admin
Enter password: secure123

Output:
Valid user
Strong password'''



try:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin":
        print("Valid user")

    if len(password) >= 8:
        print("Strong password")

except Exception as e:
    print(e)

'''6. Weather Monitoring System
   A system checks weather conditions:

* If temperature ≥ 30 → Hot day
* If humidity ≥ 70 → High humidity alert

Input:
Enter temperature: 32
Enter humidity: 75

Output:
Hot day
High humidity alert'''


try:
    temp = float(input("Enter temperature: "))
    humidity = float(input("Enter humidity: "))

    if temp >= 30:
        print("Hot day")

    if humidity >= 70:
        print("High humidity alert")

except Exception as e:
    print(e)


'''7. Salary Benefits System
   A company provides benefits:

* If salary ≥ 30000 → Eligible for PF
* If salary ≥ 50000 → Eligible for bonus

Input:
Enter salary: 55000

Output:
PF applicable
Bonus applicable'''


try:
    salary = float(input("Enter salary: "))

    if salary >= 30000:
        print("PF applicable")

    if salary >= 50000:
        print("Bonus applicable")

except Exception as e:
    print(e)

'''8. Number Property Checker
   A system evaluates number properties:

* If number % 2 == 0 → Even number
* If number % 5 == 0 → Divisible by 5

Input:
Enter number: 20

Output:
Even number
Divisible by 5'''


try:
    num = int(input("Enter number: "))

    if num % 2 == 0:
        print("Even number")

    if num % 5 == 0:
        print("Divisible by 5")

except Exception as e:
    print(e)



'''
9. Library Access System
   A library checks:

* If membership is active → Entry allowed
* If books issued < 3 → Can issue more books

Input:
Membership active (yes/no): yes
Books issued: 2

Output:
Entry allowed
Can issue more books'''


try:
    member = input("Membership active (yes/no): ")
    books = int(input("Books issued: "))

    if member == "yes":
        print("Entry allowed")

    if books < 3:
        print("Can issue more books")

except Exception as e:
    print(e)

'''10. Online Exam System
    System evaluates exam conditions:

* If marks ≥ 40 → Pass
* If attendance ≥ 75 → Eligible for certificate

Input:
Enter marks: 60
Enter attendance: 80

Output:
Pass
Eligible for certificate'''


try:
    marks = float(input("Enter marks: "))
    attendance = float(input("Enter attendance: "))

    if marks >= 40:
        print("Pass")

    if attendance >= 75:
        print("Eligible for certificate")

except Exception as e:
    print(e)


