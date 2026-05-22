customer = input("Enter customer type: ")
amount = float(input("Enter purchase amount: "))

discount = amount * 20 / 100 if customer.lower() == "premium" and amount > 5000 else amount * 10 / 100 if customer.lower() == "premium" else amount * 10 / 100 if amount > 3000 else amount * 5 / 100

final = amount - discount

print("Final Payable Amount =", final)




marks = int(input("Enter marks: "))

grade = "A+" if marks >= 90 else "A" if marks >= 75 else "B" if marks >= 60 else "C" if marks >= 50 else "Fail"

print("Grade =", grade)




salary = float(input("Enter salary: "))
exp = int(input("Enter experience: "))

bonus = salary * 30 / 100 if exp > 10 else salary * 20 / 100 if exp > 5 else salary * 10 / 100

total = salary + bonus

print("Total Salary =", total)



units = int(input("Enter units: "))

bill = units * 5 if units <= 100 else units * 7 if units <= 300 else units * 10

print("Total Bill =", bill)





year = int(input("Enter year: "))

result = "Leap Year" if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0) else "Not Leap Year"

print(result)




ch = input("Enter character: ")

result = "Alphabet" if ch.isalpha() else "Digit" if ch.isdigit() else "Special Character"

print(result)


