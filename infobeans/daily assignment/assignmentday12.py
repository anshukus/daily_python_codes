try:
    num = int(input("Enter number: "))
    count = 0

    for i in range(1, num+1):
        if num % i == 0:
            count += 1

    if count == 2:
        print("Prime Number")
    else:
        print("Not Prime Number")

except Exception as e:
    print(e)






try:
    num = int(input("Enter number: "))
    n = num + 1

    while True:
        count = 0
        for i in range(1, n+1):
            if n % i == 0:
                count += 1

        if count == 2:
            print("Next Prime =", n)
            break

        n += 1

except Exception as e:
    print(e)





try:
    num = int(input("Enter number: "))
    count = 0

    for i in range(1, num+1):
        if num % i == 0:
            count += 1

    if count > 2:
        print("Composite Number")
    else:
        print("Not Composite Number")

except Exception as e:
    print(e)



try:
    num = int(input("Enter number: "))
    count = 0

    for i in range(1, num+1):
        if num % i == 0:
            count += 1

    if count == 2:
        print("Prime Number")

        n = num + 1
        while True:
            c = 0
            for i in range(1, n+1):
                if n % i == 0:
                    c += 1
            if c == 2:
                print("Next Prime =", n)
                break
            n += 1
    else:
        print("Not Prime Number")

        n = num - 1
        while n > 1:
            c = 0
            for i in range(1, n+1):
                if n % i == 0:
                    c += 1
            if c == 2:
                print("Previous Prime =", n)
                break
            n -= 1

except Exception as e:
    print(e)



try:
    num = int(input("Enter number: "))
    n = num + 1

    while True:
        count = 0
        for i in range(1, n+1):
            if n % i == 0:
                count += 1

        if count == 2:
            print("Next Prime ID =", n)
            print("Gap =", n - num)
            break

        n += 1

except Exception as e:
    print(e)





try:
    num = int(input("Enter number: "))
    count = 0
    smallest = 0

    for i in range(1, num+1):
        if num % i == 0:
            count += 1
            if i > 1 and smallest == 0:
                smallest = i

    if count > 2:
        print("Composite Number")
    else:
        print("Not Composite Number")

    print("Factors Count =", count)
    print("Smallest Factor =", smallest)

except Exception as e:
    print(e)




try:
    num = int(input("Enter number: "))
    temp = num
    s = 0

    while temp > 0:
        digit = temp % 10
        s += digit
        temp = temp // 10

    print("Sum =", s)

    count = 0
    for i in range(1, s+1):
        if s % i == 0:
            count += 1

    if count == 2:
        print("Lucky Number")
    else:
        print("Normal Number")

except Exception as e:
    print(e)



try:
    num = int(input("Enter number: "))
    temp = num

    largest = 0
    smallest = 9

    while temp > 0:
        digit = temp % 10

        if digit > largest:
            largest = digit
        if digit < smallest:
            smallest = digit

        temp = temp // 10

    s = largest + smallest

    print("Largest =", largest)
    print("Smallest =", smallest)
    print("Sum =", s)

    count = 0
    for i in range(1, s+1):
        if s % i == 0:
            count += 1

    if count == 2:
        print("Prime")
    else:
        print("Not Prime")

except Exception as e:
    print(e)






try:
    num = int(input("Enter number: "))
    temp = num

    even = 0
    odd = 0

    while temp > 0:
        digit = temp % 10

        if digit % 2 == 0:
            even += 1
        else:
            odd += 1

        temp = temp // 10

    diff = abs(even - odd)

    print("Even Count =", even)
    print("Odd Count =", odd)
    print("Difference =", diff)

    count = 0
    if diff > 0:
        for i in range(1, diff+1):
            if diff % i == 0:
                count += 1

    if count == 2:
        print("Prime")
    else:
        print("Not Prime")

except Exception as e:
    print(e)







try:
    num = int(input("Enter number: "))
    temp = num

    zero = 0
    s = 0
    smallest = 9

    while temp > 0:
        digit = temp % 10

        if digit == 0:
            zero += 1

        s += digit

        if digit < smallest:
            smallest = digit

        temp = temp // 10

    final = (zero + s) * smallest

    print("Zero Count =", zero)
    print("Sum =", s)
    print("Smallest Digit =", smallest)
    print("Final Result =", final)

    count = 0
    if final > 0:
        for i in range(1, final+1):
            if final % i == 0:
                count += 1

    if count == 2:
        print("Prime")
    else:
        print("Not Prime")

except Exception as e:
    print(e)




















