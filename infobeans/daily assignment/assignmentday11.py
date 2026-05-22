"""1. Largest Digit in Number A cybersecurity company checks numeric passwords used in smart lockers. To identify password strength, the system finds the highest digit present in the entered password. Higher digits indicate stronger variation in the password pattern. Write a program to find the largest digit in a number using loops. Input: 57294 Output: Largest Digit = 9"""



try:
    num = int(input("Enter number: "))
    largest = 0

    while num > 0:
        digit = num % 10
        if digit > largest:
            largest = digit
        num = num // 10

    print("Largest Digit =", largest)

except Exception as e:
    print(e)



"""2.Smallest Digit in Number A manufacturing company prints serial numbers on products. During quality testing, the scanner needs to detect the smallest digit in the serial number to verify coding standards. Write a program to find the smallest digit in a number using loops. Input: 57294 Output: Smallest Digit = 2"""



try:
    num = int(input("Enter number: "))
    smallest = 9

    while num > 0:
        digit = num % 10
        if digit < smallest:
            smallest = digit
        num = num // 10

    print("Smallest Digit =", smallest)

except Exception as e:
    print(e)


"""3. First Digit of Number A university receives thousands of application IDs. The first digit of each ID represents the department code, so the admission software must read the first digit quickly. Write a program to find the first digit of a number using loops. Input: 53892 Output: First Digit = 5"""




try:
    num = int(input("Enter number: "))

    while num >= 10:
        num = num // 10

        print("First Digit =", num)

except Exception as e:
    print(e)



"""4. Numbers Divisible by 3 Between Two Numbers A school is organizing a quiz competition. Only students whose roll numbers are divisible by 3 are selected for the first round. The teacher enters a roll number range and wants the system to display eligible roll numbers. Write a program to display numbers divisible by 3 between two given numbers using loops. Input: 10 25 Output: 12 15 18 21 24"""




try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    for i in range(a, b+1):
        if i % 3 == 0:
            print(i, end=" ")

except Exception as e:
    print(e)



"""5. Count Factors of Number A mathematics learning app gives practice questions where students must know how many factors a number has. The app should automatically count the total factors of the entered number. Write a program to count total factors of a number using loops. Input: 12 Output: Factors Count = 6"""




try:
    num = int(input("Enter number: "))
    count = 0

    for i in range(1, num+1):
        if num % i == 0:
            count += 1

    print("Factors Count =", count)

except Exception as e:
    print(e)



"""6. Sum of Factors A puzzle-based game rewards users based on the sum of all factors of a chosen number. The system calculates the total score using all factors of the entered number. Write a program to find sum of factors using loops. Input: 6 Output: Sum = 12"""




try:
    num = int(input("Enter number: "))
    total = 0

    for i in range(1, num+1):
        if num % i == 0:
            total += i

    print("Sum =", total)

except Exception as e:
    print(e)


"""7. Power of a Number A scientific calculator app is used by engineering students for repeated multiplication operations. It should calculate the value of a number raised to a given power. Write a program to calculate n raised to power p using loops. Input: 2 5 Output: 32"""




try:
    n = int(input("Enter base: "))
    p = int(input("Enter power: "))
    result = 1

    for i in range(p):
        result *= n

    print(result)

except Exception as e:
    print(e)



"""8. Count Multiples of 5 Between Two Numbers A supermarket gives coupons to customers whose token numbers are multiples of 5. The manager enters a token range and wants to know how many eligible token numbers exist. Write a program to count numbers divisible by 5 between two given numbers using loops. Input: 1 20 Output: Count = 4"""





try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    count = 0

    for i in range(a, b+1):
        if i % 5 == 0:
            count += 1

    print("Count =", count)

except Exception as e:
    print(e)


"""9. Neon Number LED Unlock Game You're programming a new LED display game. The game level unlocks only when a neon number is entered. A neon number is a number where the sum of the digits of its square is equal to the number itself. Example: 9 → 9² = 81 → 8 + 1 = 9 Accept a number from the player. Check whether it is a neon number using loops. If true, display: Glowing Success! You've found the Neon Number! Otherwise display: Try again! Not quite glowing yet. Input: 9 Output: Glowing Success! You've found the Neon Number!"""



try:
    num = int(input("Enter number: "))
    square = num * num
    total = 0

    while square > 0:
        digit = square % 10
        total += digit
        square = square // 10

    if total == num:
        print("Glowing Success! You've found the Neon Number!")
    else:
        print("Try again! Not quite glowing yet.")

except Exception as e:
    print(e)


"""10. Student ID Validity Checker (Count Odd Digits) A school management system assigns numeric IDs to students. The administration wants to verify IDs by checking how many odd digits are present in each ID number. IDs with more odd digits are sent for manual review. Write a program to count the number of odd digits in a given student ID using loops. Input: 572943 Output: Odd Digits Count = 3"""

try:
    num = int(input("Enter student ID: "))
    count = 0

    while num > 0:
        digit = num % 10
        if digit % 2 != 0:
            count += 1
        num = num // 10

    print("Odd Digits Count =", count)

except Exception as e:
    print(e)



n = int(input("Enter base: "))
p = int(input("Enter power: "))
result = n**p
print(result)












