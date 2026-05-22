try:
    n = int(input("Enter n: "))
    product = 1

    for i in range(1, n+1):
        if i % 2 != 0:
            product *= i

    print(product)

except Exception as e:
    print(e)





try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    count = 0

    for i in range(a, b+1):
        if i % 7 == 0:
            count += 1

    print("Count =", count)

except Exception as e:
    print(e)




try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    for i in range(a, b+1):
        if i % 10 == 5:
            print(i, end=" ")

except Exception as e:
    print(e)






try:
    num = int(input("Enter number: "))
    temp = num
    total = 0

    while num > 0:
        digit = num % 10

        fact = 1
        for i in range(1, digit+1):
            fact *= i

        total += fact
        num = num // 10

    if total == temp:
        print("Strong Number")
    else:
        print("Not Strong Number")

except Exception as e:
    print(e)






try:
    num = int(input("Enter number: "))
    temp = num
    sum_digits = 0

    while num > 0:
        digit = num % 10
        sum_digits += digit
        num = num // 10

    if temp % sum_digits == 0:
        print("Harshad Number")
    else:
        print("Not Harshad Number")

except Exception as e:
    print(e)






try:
    num = int(input("Enter number: "))
    square = num * num

    temp = num
    flag = True

    while temp > 0:
        if temp % 10 != square % 10:
            flag = False
        temp = temp // 10
        square = square // 10

    if flag:
        print("Automorphic Number")
    else:
        print("Not Automorphic Number")

except Exception as e:
    print(e)





try:
    num = input("Enter number: ")
    flag = False

    for i in range(1, len(num)):
        if num[i] == '0':
            flag = True

    if flag:
        print("Duck Number")
    else:
        print("Not Duck Number")

except Exception as e:
    print(e)


try:
    num = int(input("Enter number: "))
    temp = num
    rev = 0

    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp = temp // 10

    diff = abs(num - rev)

    count = 0
    temp2 = diff

    if temp2 == 0:
        count = 1
    else:
        while temp2 > 0:
            count += 1
            temp2 = temp2 // 10

    print("Reverse =", rev)
    print("Difference =", diff)
    print("Digits =", count)

    if diff == 0:
        print("Perfect Match")
    elif diff % 9 == 0:
        print("Verified")
    else:
        print("Rejected")

except Exception as e:
    print(e)






try:
    num = int(input("Enter number: "))
    temp = num

    prev = temp % 10
    temp = temp // 10

    sum_diff = 0
    max_diff = 0
    count = 1

    print("Step Differences:", end=" ")

    while temp > 0:
        curr = temp % 10
        diff = abs(curr - prev)

        print(diff, end=" ")

        sum_diff += diff
        if diff > max_diff:
            max_diff = diff

        prev = curr
        temp = temp // 10
        count += 1

    print("\nSum =", sum_diff)
    print("Largest =", max_diff)

    if sum_diff % count == 0:
        print("Balanced Number")
    else:
        print("Unbalanced Number")

except Exception as e:
    print(e)










