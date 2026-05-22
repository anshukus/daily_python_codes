"""
 Number-Star Palindrome
    12344321
    123**321
    12****21
    1******1
"""
n = int(input())
i = n
while i >= 1:
    print()
    j = 1
    while j <=i:
        print(j, end ="")
        j+=1
    star = 0
    while star < n-i:
        print("*"*2, end= "")
        star += 1
    k= i
    while k >= 1:
        print(k , end = "")
        k-=1
    i -=1




"""Number Triangle with Dashes
    - - - - 1
    - - - 2 3
    - - 3 4 5
    - 4 5 6 7
    5 6 7 8 9
"""
n = int(input())
i = 1
while i <= n:
    print()
    dash = 1
    while dash <= n-i:
        print("-", end = " ")
        dash += 1
    j = i
    k=i
    while j >= 1:
        print(k ,end = " " )
        k +=1
        j -= 1
    i += 1






















