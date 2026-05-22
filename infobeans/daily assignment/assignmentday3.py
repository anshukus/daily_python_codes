try:
    distance = float(input("Enter distance (km): "))
    time = float(input("Enter time (hours): "))

    speed = distance / time

    print("Speed =", speed, "km/h")

except Exception as e:
    print(e)






try:
    wage = int(input("Enter daily wage: "))
    days = int(input("Enter number of days: "))

    salary = wage * days

    print("Salary =", salary)

except Exception as e:
    print(e)






try:
    units = int(input("Enter units: "))

    bill = units * 6

    print("Bill =", bill)

except Exception as e:
    print(e)





try:
    length = float(input("Enter length: "))
    breadth = float(input("Enter breadth: "))

    area = length * breadth

    print("Area =", area)

except Exception as e:
    print(e)



try:
    m1 = float(input("Enter marks 1: "))
    m2 = float(input("Enter marks 2: "))
    m3 = float(input("Enter marks 3: "))

    avg = (m1 + m2 + m3) / 3

    print("Average =", avg)

except Exception as e:
    print(e)





try:
    amount = float(input("Enter total amount: "))

    discount = amount * 0.10
    final = amount - discount

    print("Discount =", discount)
    print("Final =", final)

except Exception as e:
    print(e)




try:
    radius = float(input("Enter radius: "))

    area = 3.14 * radius * radius

    print("Area =", area)

except Exception as e:
    print(e)






try:
    mb = float(input("Enter MB: "))

    gb = mb / 1024

    print("GB =", gb)

except Exception as e:
    print(e)




try:
    distance = float(input("Enter distance: "))
    mileage = float(input("Enter mileage: "))
    price = float(input("Enter petrol price: "))

    fuel = distance / mileage
    cost = fuel * price

    print("Cost =", cost)

except Exception as e:
    print(e)







try:
    total = float(input("Enter total marks: "))
    obtained = float(input("Enter obtained marks: "))

    percent = (obtained / total) * 100

    print("Percentage =", percent, "%")

except Exception as e:
    print(e)






try:
    hours = int(input("Enter hours: "))
    minutes = int(input("Enter minutes: "))
    seconds = int(input("Enter seconds: "))

    total = hours*3600 + minutes*60 + seconds

    print("Total Seconds =", total)

except Exception as e:
    print(e)






try:
    amount = int(input("Enter amount: "))

    n100 = amount // 100
    amount = amount % 100

    n50 = amount // 50
    amount = amount % 50

    n10 = amount // 10

    print("₹100 x", n100)
    print("₹50 x", n50)
    print("₹10 x", n10)

except Exception as e:
    print(e)





try:
    p = float(input("Enter principal: "))
    r = float(input("Enter rate: "))
    t = float(input("Enter time: "))

    amount = p * (1 + r/100) ** t
    ci = amount - p

    print("Amount =", amount)
    print("Compound Interest =", ci)

except Exception as e:
    print(e)





try:
    cp = float(input("Enter cost price: "))
    sp = float(input("Enter selling price: "))

    if sp > cp:
        profit = sp - cp
        percent = (profit / cp) * 100
        print("Profit =", profit)
        print("Profit % =", percent)

    else:
        loss = cp - sp
        percent = (loss / cp) * 100
        print("Loss =", loss)
        print("Loss % =", percent)

except Exception as e:
    print(e)





try:
    d1 = float(input("Enter distance1: "))
    t1 = float(input("Enter time1: "))
    d2 = float(input("Enter distance2: "))
    t2 = float(input("Enter time2: "))

    total_distance = d1 + d2
    total_time = t1 + t2

    avg_speed = total_distance / total_time

    print("Average Speed =", avg_speed, "km/h")

except Exception as e:
    print(e)