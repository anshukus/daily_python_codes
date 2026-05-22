try:
    age = int(input("Enter policy age: "))
    amount = int(input("Enter claim amount: "))
    accident = input("Enter accident type: ")

    if age >= 2:
        if amount <= 50000:
            if accident.lower() == "minor":
                print("Claim Status = Approved")
            else:
                print("Claim Status = Approved with Inspection")
        else:
            if amount <= 200000:
                if accident.lower() == "major":
                    print("Claim Status = Approved with Investigation")
                else:
                    print("Claim Status = Rejected")
            else:
                print("Claim Status = Rejected")
    else:
        if accident.lower() == "minor":
            print("Claim Status = Rejected")
        else:
            print("Claim Status = Pending Review")

except Exception as e:
    print(e)






try:
    marks = int(input("Enter marks: "))
    score = int(input("Enter entrance score: "))
    category = input("Enter category: ")

    if marks >= 70:
        if score >= 80:
            if category.lower() == "general":
                print("Admission Status = Admitted")
            else:
                print("Admission Status = Admitted with Scholarship")
        else:
            if marks >= 85:
                print("Admission Status = Management Quota")
            else:
                print("Admission Status = Rejected")
    else:
        if category.lower() != "general":
            if marks >= 60:
                if score >= 70:
                    print("Admission Status = Waitlisted")
                else:
                    print("Admission Status = Rejected")
            else:
                print("Admission Status = Rejected")
        else:
            print("Admission Status = Rejected")

except Exception as e:
    print(e)



try:
    salary = int(input("Enter salary: "))
    credit = int(input("Enter credit score: "))
    loans = int(input("Enter existing loans: "))

    if salary >= 30000:
        if credit >= 750:
            if loans == 0:
                print("Risk Level = Low Risk")
            else:
                if loans <= 2:
                    print("Risk Level = Medium Risk")
                else:
                    print("Risk Level = High Risk")
        else:
            if salary >= 50000:
                if credit >= 650:
                    print("Risk Level = Medium Risk")
                else:
                    print("Risk Level = High Risk")
            else:
                print("Risk Level = High Risk")
    else:
        print("Risk Level = Not Eligible")

except Exception as e:
    print(e)


try:
    sub = input("Enter subscription: ")
    progress = int(input("Enter progress: "))
    score = int(input("Enter test score: "))

    if sub.lower() == "premium":
        if progress >= 80:
            if score >= 70:
                print("Access Status = Certificate Unlocked")
            else:
                print("Access Status = Retry Test")
        else:
            print("Access Status = Complete Course")
    else:
        if sub.lower() == "basic":
            if progress >= 50:
                print("Access Status = Limited Access")
            else:
                print("Access Status = Content Locked")
        else:
            print("Access Status = Access Denied")

except Exception as e:
    print(e)





try:
    stock = int(input("Enter stock: "))
    priority = input("Enter priority: ")
    distance = int(input("Enter distance: "))

    if stock >= 100:
        if priority.lower() == "high":
            if distance <= 200:
                print("Dispatch Status = Dispatch Immediately")
            else:
                print("Dispatch Status = Dispatch via Fast Courier")
        else:
            if stock >= 300:
                print("Dispatch Status = Bulk Dispatch")
            else:
                print("Dispatch Status = Normal Dispatch")
    else:
        if stock >= 50:
            if priority.lower() == "high":
                print("Dispatch Status = Partial Dispatch")
            else:
                print("Dispatch Status = Hold")
        else:
            print("Dispatch Status = Out of Stock")

except Exception as e:
    print(e)



try:
    amount = int(input("Enter transaction amount: "))
    location = input("Enter location: ")
    age = int(input("Enter account age: "))
    otp = input("Enter OTP status (verified/not): ")

    if amount >= 10000:
        if location.lower() == "international":
            if otp.lower() == "verified":
                print("Transaction Status = Allowed")
            else:
                print("Transaction Status = Blocked")
        else:
            if amount >= 50000:
                if age >= 2:
                    print("Transaction Status = Allowed")
                else:
                    print("Transaction Status = Flagged")
            else:
                print("Transaction Status = Allowed")
    else:
        unusual = input("Unusual activity (yes/no): ")
        if unusual.lower() == "yes":
            print("Transaction Status = Flagged")
        else:
            print("Transaction Status = Allowed")

except Exception as e:
    print(e)




try:
    demand = int(input("Enter demand: "))
    time = input("Enter time (peak/non): ")
    dist = int(input("Enter distance: "))

    if demand >= 80:
        if time.lower() == "peak":
            if dist >= 10:
                print("Fare Multiplier = 2x Fare")
            else:
                print("Fare Multiplier = 1.5x Fare")
        else:
            if demand >= 90:
                print("Fare Multiplier = 1.8x Fare")
            else:
                print("Fare Multiplier = 1.3x Fare")
    else:
        if demand >= 50:
            if time.lower() == "peak":
                print("Fare Multiplier = 1.2x Fare")
            else:
                print("Fare Multiplier = Normal Fare")
        else:
            print("Fare Multiplier = Normal Fare")

except Exception as e:
    print(e)





try:
    moisture = int(input("Enter soil moisture: "))
    temp = int(input("Enter temperature: "))
    crop = input("Enter crop type: ")

    if moisture <= 30:
        if temp >= 35:
            if crop.lower() == "wheat":
                print("Irrigation = High Water Supply")
            else:
                print("Irrigation = Moderate Supply")
        else:
            print("Irrigation = Moderate Supply")
    else:
        if moisture <= 60:
            rain = input("Rain expected (yes/no): ")
            if rain.lower() == "yes":
                print("Irrigation = Delay Irrigation")
            else:
                print("Irrigation = Light Irrigation")
        else:
            print("Irrigation = No Irrigation")

except Exception as e:
    print(e)



try:
    exp = int(input("Enter experience: "))
    rating = int(input("Enter rating: "))
    projects = int(input("Enter projects: "))
    salary = int(input("Enter salary: "))

    if exp >= 5:
        if rating >= 4:
            if projects >= 3:
                if salary <= 50000:
                    print("Promotion Status = 30% hike")
                else:
                    print("Promotion Status = 20% hike")
            else:
                print("Promotion Status = Promoted with 10% hike")
        else:
            print("Promotion Status = No Promotion")
    else:
        if rating == 5:
            print("Promotion Status = Fast Track Promotion")
        else:
            print("Promotion Status = No Promotion")

except Exception as e:
    print(e)




try:
    amount = int(input("Enter order amount: "))
    customer = input("Enter customer type: ")
    payment = input("Enter payment method: ")

    if amount >= 2000:
        if customer.lower() == "vip":
            if payment.lower() == "online":
                print("Offer = Free Dessert + 20% Discount")
            else:
                print("Offer = Free Dessert")
        else:
            if amount >= 5000:
                print("Offer = 15% Discount")
            else:
                print("Offer = 10% Discount")
    else:
        if amount >= 1000:
            if customer.lower() == "vip":
                print("Offer = 10% Discount")
            else:
                print("Offer = 5% Discount")
        else:
            print("Offer = No Offer")

except Exception as e:
    print(e)

















