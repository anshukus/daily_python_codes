print("""
1) Hollow Pyramid

        *
       * *
      *   *
     *     *
    *********

""")

n = 5

for i in range(1, n+1):

    print(" " * (n-i), end="")

    if i == 1:
        print("*")

    elif i == n:
        print("*" * (2*n-1))

    else:
        print("*" + " " * (2*i-3) + "*")



print("\n\n")





print("""
2) Hollow Rectangle

*********
*       *
*       *
*       *
*********

""")

rows = 5
cols = 9

for i in range(rows):

    for j in range(cols):

        if i == 0 or i == rows-1 or j == 0 or j == cols-1:
            print("*", end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""
3) X Star Pattern

*   *
 * *
  *
 * *
*   *

""")

n = 5

for i in range(n):

    for j in range(n):

        if i == j or i+j == n-1:
            print("*", end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""
4) Vertical Diamond

   *
  * *
 *   *
*     *
 *   *
  * *
   *

""")

n = 4

for i in range(1, n+1):

    print(" " * (n-i), end="")

    if i == 1:
        print("*")

    else:
        print("*" + " " * (2*i-3) + "*")

for i in range(n-1, 0, -1):

    print(" " * (n-i), end="")

    if i == 1:
        print("*")

    else:
        print("*" + " " * (2*i-3) + "*")



print("\n\n")





print("""
5) Number-Star Palindrome

12344321
123**321
12****21
1******1

""")

n = 4

for i in range(n):

    for j in range(1, n-i+1):
        print(j, end="")

    print("*" * (2*i), end="")

    for j in range(n-i, 0, -1):
        print(j, end="")

    print()



print("\n\n")





print("""
6) Number Triangle with Dashes

- - - - 1
- - - 2 3
- - 3 4 5
- 4 5 6 7
5 6 7 8 9

""")

n = 5

for i in range(1, n+1):

    print("- " * (n-i), end="")

    for j in range(i):
        print(i+j, end=" ")

    print()



print("\n\n")





print("""
7) Reverse Number Triangle

- - - -
2 - - -
4 3 - -
6 5 4 -
8 7 6 5

""")

n = 5

for i in range(1, n+1):

    for j in range(i):

        if j < i-1:
            print(2*i-j-2, end=" ")

        else:
            print("-", end=" ")

    print()



print("\n\n")





print("""
8) Border Number Pattern

1 2 3 4 5
2       5
3       5
4       5
5 5 5 5 5

""")

n = 5

for i in range(1, n+1):

    for j in range(1, n+1):

        if i == 1:
            print(j, end=" ")

        elif i == n:
            print(5, end=" ")

        elif j == 1:
            print(i, end=" ")

        elif j == n:
            print(5, end=" ")

        else:
            print(" ", end=" ")

    print()



print("\n\n")





print("""
9) Hollow Diamond Square

***********
****   ****
***     ***
**       **
*         *
*         *
**       **
***     ***
****   ****
***********

""")

n = 5

for i in range(n):

    print("*" * (n-i), end="")
    print(" " * (2*i+1), end="")
    print("*" * (n-i))

for i in range(n-1, -1, -1):

    print("*" * (n-i), end="")
    print(" " * (2*i+1), end="")
    print("*" * (n-i)) 

print("""
10) Slanted Star Block

****
 ****
  ****
   ****

""")


n = 4

for i in range(n):
    print(" " * i + "****")



print("\n\n")





print("""
11) Butterfly Number Pattern

1      1
12    21
123  321
12344321
123  321
12    21
1      1

""")


n = 4

for i in range(1, n+1):

    for j in range(1, i+1):
        print(j, end="")

    print(" " * (2*(n-i)), end="")

    for j in range(i, 0, -1):
        print(j, end="")

    print()


for i in range(n-1, 0, -1):

    for j in range(1, i+1):
        print(j, end="")

    print(" " * (2*(n-i)), end="")

    for j in range(i, 0, -1):
        print(j, end="")

    print()



print("\n\n")





print("""
12) Hollow Diamond Numbers

   1
  2 2
 3   3
4     4
 3   3
  2 2
   1

""")


n = 4

for i in range(1, n+1):

    print(" " * (n-i), end="")

    if i == 1:
        print(i)

    else:
        print(str(i) + " " * (2*i-3) + str(i))


for i in range(n-1, 0, -1):

    print(" " * (n-i), end="")

    if i == 1:
        print(i)

    else:
        print(str(i) + " " * (2*i-3) + str(i))



print("\n\n")





print("""
13) Number X Pattern

1   5
 2 4
  3
 2 4
1   5

""")


n = 5

for i in range(n):

    for j in range(n):

        if i == j:
            print(j+1, end="")

        elif i+j == n-1:
            print(j+1, end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""
14) Spiral Number Square

 1   2   3   4
12  13  14   5
11  16  15   6
10   9   8   7

""")


matrix = [
    [1,2,3,4],
    [12,13,14,5],
    [11,16,15,6],
    [10,9,8,7]
]

for row in matrix:
    for val in row:
        print(val, end="\t")
    print()



print("\n\n")





print("""
15) Zig-Zag Star

*   *   *
  *   *
*   *   *

""")


print("*   *   *")
print("  *   *")
print("*   *   *")



print("\n\n")





print("""
16) Palindrome Pyramid

        1
       121
      12321
     1234321
    123454321

""")


n = 5

for i in range(1, n+1):

    print(" " * (n-i), end="")

    for j in range(1, i+1):
        print(j, end="")

    for j in range(i-1, 0, -1):
        print(j, end="")

    print()



print("\n\n")





print("""
17) Hollow Hourglass

* * * * *
  *     *
    * *
      *
    * *
  *     *
* * * * *

""")


print("* * * * *")
print("  *     *")
print("    * *")
print("      *")
print("    * *")
print("  *     *")
print("* * * * *")



print("\n\n")





print("""
18) Binary Floyd Triangle

1
0 1
1 0 1
0 1 0 1

""")


n = 4

for i in range(1, n+1):

    for j in range(i):

        print((i+j)%2, end=" ")

    print()



print("\n\n")





print("""
19) Reverse Number Cross

5   5
 4 4
  3
 4 4
5   5

""")


n = 5

for i in range(n):

    for j in range(n):

        if i == j:
            print(n-j, end="")

        elif i+j == n-1:
            print(n-j, end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""
20) Continuous Diamond Numbers

       1
      2 3
     4 5 6
    7 8 9 10
     4 5 6
      2 3
       1

""")


num = 1
n = 4

for i in range(1, n+1):

    print(" " * (n-i), end="")

    temp = num

    for j in range(i):
        print(temp, end=" ")
        temp += 1

    num = temp
    print()


for i in range(n-1, 0, -1):

    print(" " * (n-i), end="")

    temp = 1

    for j in range(i):
        print(temp+i-1+j, end=" ")

    print()



print("\n\n")





print("""
21) Hollow Pyramid (Practice)

        *
       * *
      *   *
     *     *
    *********

""")


n = 5

for i in range(1, n+1):

    print(" " * (n-i), end="")

    if i == 1:
        print("*")

    elif i == n:
        print("*" * (2*n-1))

    else:
        print("*" + " " * (2*i-3) + "*")



print("\n\n")





print("""
22) Inverted Hollow Pyramid

*********
 *     *
  *   *
   * *
    *

""")


n = 5

for i in range(n, 0, -1):

    print(" " * (n-i), end="")

    if i == n:
        print("*" * (2*n-1))

    elif i == 1:
        print("*")

    else:
        print("*" + " " * (2*i-3) + "*")



print("\n\n")





print("""
23) Plus Star Pattern

    *
    *
*********
    *
    *

""")


for i in range(5):

    for j in range(9):

        if j == 4 or i == 2:
            print("*", end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""
24) Hollow X Pattern

*   *
 * *
  *
 * *
*   *

""")


n = 5

for i in range(n):

    for j in range(n):

        if i == j or i+j == n-1:
            print("*", end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""
25) Number Sandglass

123454321
 1234321
  12321
   121
    1
   121
  12321
 1234321
123454321

""")


n = 5

for i in range(n, 0, -1):

    print(" " * (n-i), end="")

    for j in range(1, i+1):
        print(j, end="")

    for j in range(i-1, 0, -1):
        print(j, end="")

    print()


for i in range(2, n+1):

    print(" " * (n-i), end="")

    for j in range(1, i+1):
        print(j, end="")

    for j in range(i-1, 0, -1):
        print(j, end="")

    print()



print("\n\n")





print("""
26) Right Hollow Number Triangle

1
12
1 3
1  4
12345

""")


n = 5

for i in range(1, n+1):

    for j in range(1, i+1):

        if i == n or j == 1 or j == i:
            print(j, end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""
27) Continuous Number Pyramid

        1
       2 3
      4 5 6
     7 8 9 10

""")


n = 4
num = 1

for i in range(1, n+1):

    print(" " * (n-i), end="")

    for j in range(i):
        print(num, end=" ")
        num += 1

    print()



print("\n\n")





print("""
28) Hollow Square

*****
*   *
*   *
*   *
*****

""")


n = 5

for i in range(n):

    for j in range(n):

        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""
29) Diagonal Number Square

1 - - -
- 2 - -
- - 3 -
- - - 4

""")


n = 4

for i in range(n):

    for j in range(n):

        if i == j:
            print(i+1, end=" ")

        else:
            print("-", end=" ")

    print()



print("\n\n")





print("""
30) Extended Slanted Star Block

****
 ****
  ****
   ****
    ****

""")


n = 5

for i in range(n):
    print(" " * i + "****")



