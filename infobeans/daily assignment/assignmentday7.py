try:
    units = int(input("Enter units consumed: "))

    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = (100 * 5) + (units - 100) * 7
    else:
        bill = (100 * 5) + (100 * 7) + (units - 200) * 10

    print("Total Electricity Bill: ₹", bill)

except Exception as e:
    print(e)






try:
    marks = float(input("Enter marks: "))

    if marks >= 90:
        print("Grade: A")
    elif marks >= 75:
        print("Grade: B")
    elif marks >= 60:
        print("Grade: C")
    elif marks >= 50:
        print("Grade: D")
    else:
        print("Grade: Fail")

except Exception as e:
    print(e)







try:
    income = float(input("Enter annual income: "))

    if income <= 250000:
        tax = 0
    elif income <= 500000:
        tax = (income - 250000) * 5 / 100
    elif income <= 1000000:
        tax = (250000 * 5 / 100) + (income - 500000) * 20 / 100
    else:
        tax = (250000 * 5 / 100) + (500000 * 20 / 100) + (income - 1000000) * 30 / 100

    print("Tax Payable: ₹", tax)

except Exception as e:
    print(e)








try:
    amount = float(input("Enter purchase amount: "))

    if amount > 5000:
        final = amount - (amount * 20 / 100)
    elif amount >= 2000:
        final = amount - (amount * 10 / 100)
    else:
        final = amount - (amount * 5 / 100)

    print("Final Amount: ₹", final)

except Exception as e:
    print(e)






try:
    age = int(input("Enter age: "))

    if age < 12:
        price = 100
    elif age <= 60:
        price = 200
    else:
        price = 150

    print("Ticket Price: ₹", price)

except Exception as e:
    print(e)







try:
    salary = float(input("Enter salary: "))
    exp = int(input("Enter experience: "))

    if exp > 10:
        bonus = salary * 20 / 100
    elif exp >= 5:
        bonus = salary * 10 / 100
    elif exp >= 2:
        bonus = salary * 5 / 100
    else:
        bonus = 0

    print("Bonus Amount: ₹", bonus)

except Exception as e:
    print(e)







try:
    balance = float(input("Enter account balance: "))

    if balance < 1000:
        print("Withdrawal not allowed")
    elif balance <= 5000:
        print("Maximum Withdrawal Limit: ₹1000")
    else:
        print("Maximum Withdrawal Limit: ₹5000")

except Exception as e:
    print(e)






try:
    temp = float(input("Enter temperature: "))

    if temp < 0:
        print("Weather Condition: Freezing")
    elif temp <= 20:
        print("Weather Condition: Cold")
    elif temp <= 35:
        print("Weather Condition: Warm")
    else:
        print("Weather Condition: Hot")

except Exception as e:
    print(e)







try:
    att = float(input("Enter attendance percentage: "))

    if att >= 75:
        print("Status: Eligible")
    elif att >= 60:
        print("Status: Eligible with warning")
    else:
        print("Status: Not Eligible")

except Exception as e:
    print(e)






try:
    data = float(input("Enter daily data usage: "))

    if data > 3:
        print("Recommended Plan: Premium Plan")
    elif data >= 1:
        print("Recommended Plan: Standard Plan")
    else:
        print("Recommended Plan: Basic Plan")

except Exception as e:
    print(e)






try:
    dist = int(input("Enter distance: "))
    cls = input("Enter class (Sleeper/AC): ")

    if dist <= 100:
        if cls.lower() == "sleeper":
            fare = 100
        else:
            fare = 200
    elif dist <= 500:
        if cls.lower() == "sleeper":
            fare = 300
        else:
            fare = 600
    else:
        if cls.lower() == "sleeper":
            fare = 500
        else:
            fare = 1000

    print("Total Fare: ₹", fare)

except Exception as e:
    print(e)







try:
    bill = float(input("Enter bill amount: "))

    if bill <= 1000:
        gst = bill * 5 / 100
    elif bill <= 5000:
        gst = bill * 12 / 100
    else:
        gst = bill * 18 / 100

    total = bill + gst

    if bill > 3000:
        total = total + 200

    print("Final Bill Amount: ₹", total)

except Exception as e:
    print(e)







try:
    salary = float(input("Enter salary: "))
    rating = int(input("Enter rating: "))

    if rating == 5:
        new_salary = salary + salary * 25 / 100
    elif rating == 4:
        new_salary = salary + salary * 20 / 100
    elif rating == 3:
        new_salary = salary + salary * 10 / 100
    elif rating == 2:
        new_salary = salary + salary * 5 / 100
    else:
        new_salary = salary

    if salary < 20000 and rating >= 4:
        new_salary = new_salary + 2000

    print("Revised Salary: ₹", new_salary)

except Exception as e:
    print(e)






try:
    course = input("Enter course category: ")
    user = input("Enter user type: ")

    if course.lower() == "programming":
        fee = 5000
    elif course.lower() == "design":
        fee = 4000
    else:
        fee = 3000

    if user.lower() == "student":
        final = fee - fee * 20 / 100
    elif user.lower() == "working professional":
        final = fee - fee * 10 / 100
    else:
        final = fee

    print("Final Course Fee: ₹", final)

except Exception as e:
    print(e)





try:
    vehicle = input("Enter vehicle type: ")
    hours = int(input("Enter hours parked: "))

    if vehicle.lower() == "bike":
        rate = 10
    elif vehicle.lower() == "car":
        rate = 20
    else:
        rate = 50

    total = rate * hours

    if hours > 5:
        total = total + 100

    print("Total Parking Fee: ₹", total)

except Exception as e:
    print(e)










