"""1. Smart Credit Card Approval System

A bank evaluates credit card applications based on income, credit score, employment type, and existing debt.

If income is greater than or equal to 50000, then check credit score. If credit score is greater than or equal to 750, then check debt. If debt is less than 20000, approve Premium Card; otherwise approve Gold Card. If credit score is less than 750, then check employment type. If employment is government and credit score is at least 650, approve Gold Card; otherwise reject.

If income is less than 50000, then check if income is at least 30000 and credit score is at least 700. If yes, approve Silver Card; otherwise reject.

Input:
Income = 45000
Credit Score = 720
Employment = private
Debt = 10000

Output:
Card Type = Silver Card"""


try:

    income=int(input("Enter your monthly income :"))
    credit_score=int(input("Enter your credit score :"))
    employement_type= input("Enter your employment type :").lower()
    existing_debt=int(input("Enter your existing debt :"))

    if income>=50000:
         if credit_score >=750:
              if existing_debt <20000:
                     print("approve Premium Card")
              else:
                     print("approve Gold Card")
         elif employement_type=="government" and credit_score>=650:
                print("approve Gold Card")
              
         else:
              print("rejected")
    elif income>=30000 and credit_score>=700:
            print("approve Silver Card")
    else:
           print("rejected")
except Exception as e:
      print(e)





#all test cases passed by this below code  
# OOPS code 

class smart:
  def credit_card(hate_you_s):

   try:

    income=int(input("Enter your monthly income :"))
    credit_score=int(input("Enter your credit score :"))
    employement_type= input("Enter your employment type :").lower()
    existing_debt=int(input("Enter your existing debt :"))

    if income>=50000:
         if credit_score >=750:
              if existing_debt <20000:
                     return "approve Premium Card"
              else:
                     return "approve Gold Card"
         elif employement_type=="government" and credit_score>=650:
                return "approve Gold Card"
              
         else:
              return "rejected"
    elif income>=30000 and credit_score>=700:
            return "approve Silver Card"
    else:
           return "rejected"
   except Exception as e:
      return e

obj=smart()
a=obj.credit_card()
print(a)


"""2. Hospital Emergency Priority System

A hospital assigns treatment priority based on age, severity, and insurance.

If severity is critical, then check age. If age is 60 or above, assign Immediate ICU; otherwise assign Emergency Ward.

If severity is moderate, then check insurance. If insured, assign Priority Treatment; otherwise assign General Queue.

If severity is low, then check age. If age is less than 10, assign Pediatric Priority; otherwise assign Wait.

Input:
Age = 65
Severity = critical
Insurance = yes

Output:
Treatment = Immediate ICU"""


"""class hospital:
    def emergency_priority(anshu):
        try:
            age=int(input("Enter your age :"))
            severity= input("Enter severity :").lower()
            insurance= input("Enter insurance :") """



print("assignment:- 2:")

try:
    age = int(input("Enter age: "))
    severity = input("Enter severity: ")
    insurance = input("Enter insurance: ")

    if severity.lower() == "critical":
        if age >= 60:
            print("Treatment = Immediate ICU")
        else:
            print("Treatment = Emergency Ward")
    else:
        if severity.lower() == "moderate":
            if insurance.lower() == "yes":
                print("Treatment = Priority Treatment")
            else:
                print("Treatment = General Queue")
        else:
            if age < 10:
                print("Treatment = Pediatric Priority")
            else:
                print("Treatment = Wait")

except Exception as e:
    print(e)



print("assignment:- 3:")


try:
    marks = int(input("Enter marks: "))
    income = int(input("Enter income: "))
    category = input("Enter category: ")

    if marks >= 85:
        if income <= 300000:
            if category.lower() != "general":
                print("Scholarship = Full Scholarship")
            else:
                print("Scholarship = 75% Scholarship")
        else:
            print("Scholarship = 50% Scholarship")
    else:
        if marks >= 70:
            if income <= 200000:
                print("Scholarship = 50% Scholarship")
            else:
                print("Scholarship = 25% Scholarship")
        else:
            print("Scholarship = No Scholarship")

except Exception as e:
    print(e)



print("assignment:- 4:")

try:
    cls = input("Enter class: ")
    dist = int(input("Enter distance: "))
    booking = input("Enter booking time: ")

    if cls.lower() == "business":
        if dist > 1000:
            print("Ticket Price = 8000")
        else:
            print("Ticket Price = 5000")
    else:
        if dist > 1000:
            if booking.lower() == "early":
                print("Ticket Price = 4000")
            else:
                print("Ticket Price = 5000")
        else:
            print("Ticket Price = 2500")

except Exception as e:
    print(e)




print("assignment:- 5:")


try:
    marks = int(input("Enter marks: "))
    att = int(input("Enter attendance: "))
    internal = int(input("Enter internal marks: "))

    if marks >= 40:
        if att >= 75:
            if internal >= 20:
                print("Result = Pass")
            else:
                print("Result = Grace Pass")
        else:
            print("Result = Detained")
    else:
        if marks >= 35:
            if internal >= 25:
                print("Result = Reappear")
            else:
                print("Result = Fail")
        else:
            print("Result = Fail")

except Exception as e:
    print(e)



print("assignment:- 6:")


try:
    amount = int(input("Enter amount: "))
    location = input("Enter location: ")
    device = input("Enter device: ")
    trans = int(input("Enter transaction count: "))

    if amount >= 50000:
        if location.lower() == "international":
            if device.lower() == "new":
                if trans > 3:
                    print("Risk Level = High Risk (Blocked)")
                else:
                    print("Risk Level = Medium Risk")
            else:
                print("Risk Level = Medium Risk")
        else:
            if trans > 5:
                print("Risk Level = Medium Risk")
            else:
                print("Risk Level = Low Risk")
    else:
        unusual = input("Unusual activity (yes/no): ")
        if unusual.lower() == "yes":
            if device.lower() == "new":
                print("Risk Level = Medium Risk")
            else:
                print("Risk Level = Low Risk")
        else:
            print("Risk Level = Safe")

except Exception as e:
    print(e)





print("assignment:- 7:")



try:
    marks = int(input("Enter marks: "))
    backlog = int(input("Enter backlog: "))
    project = int(input("Enter project score: "))

    if marks >= 75:
        if backlog == 0:
            if project >= 80:
                print("Result = First Class with Distinction")
            else:
                print("Result = First Class")
        else:
            print("Result = First Class")
    else:
        if marks >= 60:
            if backlog <= 2:
                print("Result = Second Class")
            else:
                print("Result = Pass Class")
        else:
            if marks >= 50:
                print("Result = Pass")
            else:
                print("Result = Fail")

except Exception as e:
    print(e)



print("assignment:- 8:")


try:
    demand = int(input("Enter demand: "))
    stock = int(input("Enter stock: "))
    user = input("Enter user type: ")
    fest = input("Festival (yes/no): ")

    if demand >= 80:
        if stock < 50:
            if user.lower() == "premium":
                if fest.lower() == "yes":
                    print("Discount = 20%")
                else:
                    print("Discount = 10%")
            else:
                print("Discount = 0%")
        else:
            print("Discount = 5%")
    else:
        if demand >= 40:
            if fest.lower() == "yes":
                print("Discount = 10%")
            else:
                print("Discount = 0%")
        else:
            if stock > 200:
                print("Discount = 15%")
            else:
                print("Discount = 0%")

except Exception as e:
    print(e)






print("assignment:- 9:")


try:
    salary = int(input("Enter salary: "))
    age = int(input("Enter age: "))
    credit = int(input("Enter credit score: "))
    emi = int(input("Enter EMI: "))

    if salary >= 40000:
        if age >= 21:
            if age <= 60:
                if credit >= 750:
                    if emi <= salary * 0.4:
                        print("Loan Status = Approved at 8%")
                    else:
                        print("Loan Status = Approved at 10%")
                else:
                    if credit >= 650:
                        print("Loan Status = Approved at 12%")
                    else:
                        print("Loan Status = Rejected")
            else:
                print("Loan Status = Rejected")
        else:
            print("Loan Status = Rejected")
    else:
        if salary >= 25000:
            if credit >= 700:
                print("Loan Status = Approved at 13%")
            else:
                print("Loan Status = Rejected")
        else:
            print("Loan Status = Rejected")

except Exception as e:
    print(e)




print("assignment:- 10:")


try:
    age = int(input("Enter age: "))
    bmi = float(input("Enter BMI: "))
    run = int(input("Enter running time: "))
    medical = input("Enter medical status: ")

    if age >= 18:
        if age <= 25:
            if bmi >= 18:
                if bmi <= 25:
                    if run <= 15:
                        if medical.lower() == "fit":
                            print("Selection Status = Selected")
                        else:
                            print("Selection Status = Medical Reject")
                    else:
                        print("Selection Status = Physical Fail")
                else:
                    print("Selection Status = BMI Fail")
            else:
                print("Selection Status = BMI Fail")
        else:
            if age <= 30:
                if run <= 14:
                    if medical.lower() == "fit":
                        print("Selection Status = Conditional Selection")
                    else:
                        print("Selection Status = Rejected")
                else:
                    print("Selection Status = Rejected")
            else:
                print("Selection Status = Not Eligible")
    else:
        print("Selection Status = Not Eligible")

except Exception as e:
    print(e)














