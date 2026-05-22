
"""Assignment 1: Time Converter
========================================

An event management company is developing a scheduling system. One of the key tasks is converting the duration of events from total seconds (which their sensor system records) into a more human-readable format of hours, minutes, and seconds.

Write a Python program that:
- Accepts the total event duration in seconds as input.
- Calculates how many hours, minutes, and seconds it corresponds to.
- Displays the output in the format:
  Hours: x, Minutes: y, Seconds: z

Sample Input:
Total event duration in seconds: 3672

Sample Output:
Hours: 1, Minutes: 1, Seconds: 12"""



# ---------code --------



try:

   time=int(input("enter seconds :"))

   hours=time//3600
   minutes=(time-3600*hours)//60
   seconds=time%60

   print(f"{hours}:{minutes}:{seconds}")

except Exception as e:
   print(e)

print("\n\n")




"""Assignment 2: Lifetime Calculator
========================================

You are developing a feature for a health and wellness mobile app that helps users understand how long they've been alive in a more tangible way.

Write a Python program that:
- Accepts the user’s age in years as input.
- Calculates the approximate number of:
  Days lived (1 year = 365 days)
  Hours lived
  Minutes lived
- Displays the output in the format:

You've lived approximately:
Days: xxx
Hours: yyy
Minutes: zzz

Sample Input:
Enter your age in years: 18

Sample Output:
You've lived approximately:
Days: 6570
Hours: 157680
Minutes: 9460800"""



#----------code ----------



try:

   years,months,days =map(int,input("Enter your age in years,months and days :").split())

   days=days+(months*30)+(12*30*years)
   hours=days*24
   minutes=hours*60

   print(f"You've lived approximatly:\nDays:{days} \nHours:{hours} \nMinutes:{minutes}")

except Exception as e:
           print(e)

print("\n\n")




"""Assignment 3: Split the Bill
========================================

You and your friends went out to eat. The bill was quite high and you want to split it evenly.

Write a Python program that:
- Accepts the total bill amount.
- Accepts the number of friends.
- Displays how much each person should pay.

Example:
Total bill = 1250
Friends = 5
Each should pay = 250.0
"""



#---------code ----------


try:

  bill,friends= map(int,input("Enter bill amount and number of friends :").split())

  if bill%friends==0:
     partion=bill/friends
     print("Each person should pay ",partion)

  else:

     partion=bill//friends
     jyada=partion+bill%friends
     print("each friend should pay ",partion ,"but one of them should pay",jyada)

except Exception as e:
     print(e)

print("\n\n")



"""
Assignment 4: Travel Fare Calculator
========================================

A cab company charges ₹15 per kilometer.

Write a Python program that:
- Accepts the number of kilometers traveled.
- Calculates the total fare.
- Displays the result.

Example:
Distance = 20 km
Total fare = ₹300     """




#----------------code---------------


try:

    distance=int(input("Enter the distance in kilometer you want to travel :"))
    fare=15*distance
    print(f"Distance = {distance} km \nyour total fare is = ₹{fare}")

except Exception as e:
    print(e)

print("\n\n")




"""Assignment 5: Shopping Tax Calculator
========================================

Your shopping cart total doesn’t include tax. A 12% GST is applied.

Write a Python program that:
- Accepts the cart total amount.
- Calculates 12% tax.
- Displays the tax and final total amount.

Example:
Cart = ₹2000
Tax = ₹240
Total = ₹2240   """



#---------------code----------------



try:

    a,b,c=map(int,input("Enter shirt ,pants,tshirt price:").split())

    cart=a+b+c

    tax=a*0.12+b*0.12+c*0.12

    total=cart+tax

    print(f"Cart = ₹{cart} \nTax = ₹{tax} \nTotal = ₹{total}")

except Exception as e:
    print(e)

print("\n\n")



"""Assignment 6: Smart Coin Machine
========================================

You insert an amount into a vending machine. It returns coins using the largest denominations possible (₹10 and ₹5).

Write a Python program that:
- Accepts the total amount.
- Calculates how many ₹10 coins and ₹5 coins will be dispensed.
- Displays the result.

Example:
Amount = ₹35
Output = ₹10 x 3, ₹5 x 1  """



#----------------code-------------


try:

    amount= int(input("Enter amount :"))
    if amount % 5 == 0:
        coin_10 = int(amount // 10)
        coin_5  = amount % 10
        print(f"Amount = ₹{amount} \nOutput = ₹10 x {coin_10} ,₹5 x {coin_5}")
    else:
        print(" invalid amount ")
except Exception as e:
    print(e)

print("\n\n")


"""Assignment 7: Temperature Converter
========================================

A weather application needs to convert temperature from Celsius to Fahrenheit.

Write a Python program that:
- Accepts temperature in Celsius as input.
- Converts it to Fahrenheit using the formula:
  F = (C × 9/5) + 32
- Displays the result.

Example:
Celsius = 25
Fahrenheit = 77.0  """


#--------------------code---------------------


celsius = int(input("Enter tempreture in celsius : "))
