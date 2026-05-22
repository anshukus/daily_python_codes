print(""" 1. A bank wants to automate its loan approval process. The system should take salary, credit score, and number of existing loans as input. If the salary is greater than or equal to 30000, then it should check the credit score. If the credit score is greater than or equal to 750, the loan should be approved. Otherwise, it should check the number of existing loans. If the existing loans are less than 2, the loan should be conditionally approved; otherwise, it should be rejected. If the salary is less than 30000, the loan should be rejected. Display the final loan status. Input: Salary = 40000 Credit Score = 720 Existing Loans = 1 Output: Loan Status = Conditional Approval \n \n  """)





try:
    salary = float(input("Enter salary: "))
    credit = int(input("Enter credit score: "))
    loans = int(input("Enter existing loans: "))

    if salary >= 30000:
        if credit >= 750:s
            print("Loan Status = Approved")
        else:
            if loans < 2:
                print("Loan Status = Conditional Approval")
            else:
                print("Loan Status = Rejected")
    else:
        print("Loan Status = Rejected")

except Exception as e:
    print(e)


print("""2. An e-commerce website provides discounts based on the cart value and user type. The system should take cart value and user type (premium or regular) as input. If the cart value is greater than or equal to 5000, then check the user type. If the user is premium, apply a 20% discount; otherwise, apply a 10% discount. If the cart value is less than 5000, then check if it is greater than or equal to 2000. If yes, apply a 5% discount; otherwise, no discount is applied. Display the final payable amount. Input: Cart Value = 6000 User Type = Premium Output: Final Amount = 4800  \n \n""")


try:
    cart = float(input("Enter cart value: "))
    user = input("Enter user type (premium/regular): ")

    if cart >= 5000:
        if user.lower() == "premium":
            final = cart - (cart * 20 / 100)
        else:
            final = cart - (cart * 10 / 100)
    else:
        if cart >= 2000:
            final = cart - (cart * 5 / 100)
        else:
            final = cart

    print("Final Amount =", final)

except Exception as e:
    print(e)



print("""3. A smart electricity monitoring system categorizes usage levels for better energy management. The system should take the number of units consumed as input. If the units are greater than or equal to 100, then check further. If the units are greater than or equal to 300, assign "High Usage". Otherwise, check again. If the units are greater than or equal to 200, assign "Moderate Usage"; otherwise, assign "Normal Usage". If the units are less than 100, assign "Low Usage". Display the usage category. Input: Units = 220 Output: Usage Category = Moderate Usage \n \n """)

try:
    units = int(input("Enter units: "))

    if units >= 100:
        if units >= 300:
            print("Usage Category = High Usage")
        else:
            if units >= 200:
                print("Usage Category = Moderate Usage")
            else:
                print("Usage Category = Normal Usage")
    else:
        print("Usage Category = Low Usage")

except Exception as e:
    print(e)


print("""4. A gym provides personalized plans based on age, weight, and fitness goal. The system should take age, weight, and goal (weight loss or muscle gain) as input. If the age is greater than or equal to 18, then check the weight. If the weight is greater than or equal to 80, then check the goal. If the goal is "weight loss", assign "Cardio Plan"; otherwise, assign "Strength Plan". If the weight is less than 80, assign "General Fitness Plan". If the age is less than 18, display "Not Allowed". Display the recommended plan. Input: Age = 25 Weight = 85 Goal = weight loss Output: Plan = Cardio Plan \n \n""")


try:
    age = int(input("Enter age: "))
    weight = float(input("Enter weight: "))
    goal = input("Enter goal (weight loss/muscle gain): ")

    if age >= 18:
        if weight >= 80:
            if goal.lower() == "weight loss":
                print("Plan = Cardio Plan")
            else:
                print("Plan = Strength Plan")
        else:
            print("Plan = General Fitness Plan")
    else:
        print("Plan = Not Allowed")

except Exception as e:
    print(e)




try:
    balance = float(input("Enter balance: "))
    amount = float(input("Enter withdrawal amount: "))
    pin = input("Enter PIN status (correct/incorrect): ")

    if balance >= amount:
        if amount <= 10000:
            if pin.lower() == "correct":
                print("Transaction Successful")
            else:
                print("Invalid PIN")
        else:
            print("Limit Exceeded")
    else:
        print("Insufficient Balance")

except Exception as e:
    print(e)



try:
    age = int(input("Enter age: "))
    show = input("Enter show time (morning/evening): ")
    day = input("Enter day type (weekday/weekend): ")

    if age < 18:
        if show.lower() == "morning":
            price = 100
        else:
            price = 150
    else:
        if show.lower() == "evening":
            if day.lower() == "weekend":
                price = 300
            else:
                price = 250
        else:
            price = 200

    print("Ticket Price =", price)

except Exception as e:
    print(e)




try:
    exp = int(input("Enter experience: "))
    rating = float(input("Enter rating: "))
    salary = float(input("Enter salary: "))

    if exp >= 5:
        if rating >= 4:
            if salary < 50000:
                bonus = salary * 20 / 100
            else:
                bonus = salary * 10 / 100
        else:
            bonus = salary * 5 / 100
    else:
        bonus = 0

    print("Bonus =", bonus)

except Exception as e:
    print(e)




try:
    u1 = int(input("Enter unit1: "))
    u2 = int(input("Enter unit2: "))
    u3 = int(input("Enter unit3: "))
    u4 = int(input("Enter unit4: "))
    u5 = int(input("Enter unit5: "))
    u6 = int(input("Enter unit6: "))

    if u1 >= u2:
        max1 = u1
    else:
        max1 = u2

    if max1 >= u3:
        max2 = max1
    else:
        max2 = u3

    if max2 >= u4:
        max3 = max2
    else:
        max3 = u4

    if max3 >= u5:
        max4 = max3
    else:
        max4 = u5

    if max4 >= u6:
        max_final = max4
    else:
        max_final = u6

    print("Highest Stock =", max_final)

except Exception as e:
    print(e)