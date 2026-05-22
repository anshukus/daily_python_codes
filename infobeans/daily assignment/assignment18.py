





print("""

2) Number Rectangle

12345
12345
12345
12345
12345

""")

for i in range(5):

    for j in range(1, 6):
        print(j, end="")

    print()



print("\n\n")





print("""

3) Repeated Number Pattern

11111
22222
33333
44444
55555

""")

for i in range(1, 6):

    print(str(i) * 5)



print("\n\n")





print("""

4) Binary Triangle

1
00
111
0000
11111

""")

for i in range(1, 6):

    if i % 2 != 0:
        print("1" * i)

    else:
        print("0" * i)



print("\n\n")





print("""

5) Star Triangle

*
**
***
****
*****

""")

for i in range(1, 6):
    print("*" * i)



print("\n\n")





print("""

6) Number Triangle

1
12
123
1234
12345

""")

for i in range(1, 6):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

7) Repeated Number Triangle

1
22
333
4444
55555

""")

for i in range(1, 6):
    print(str(i) * i)



print("\n\n")





print("""

8) Alphabet Triangle

A
AB
ABC
ABCD
ABCDE

""")

for i in range(1, 6):

    for j in range(i):
        print(chr(65+j), end="")

    print()



print("\n\n")





print("""

9) Small Alphabet Triangle

a
ab
abc
abcd
abcde

""")

for i in range(1, 6):

    for j in range(i):
        print(chr(97+j), end="")

    print()



print("\n\n")





print("""

10) Binary Sequence Pattern

1
01
101
0101
10101

""")

for i in range(1, 6):

    for j in range(i):

        print((i+j)%2, end="")

    print()



print("\n\n")





print("""

11) Floyd Triangle

1
23
456
78910

""")

num = 1

for i in range(1, 5):

    for j in range(i):

        print(num, end="")
        num += 1

    print()



print("\n\n")





print("""

print("""

1) Alphabet Repeat Triangle

A
BB
CCC
DDDD
EEEEE

""")


for i in range(1, 6):

    print(chr(64+i) * i)



print("\n\n")





print("""

2) Continuous Alphabet Pattern

a
bc
def
ghij
klmno

""")


ch = 97

for i in range(1, 6):

    for j in range(i):

        print(chr(ch), end="")
        ch += 1

    print()



print("\n\n")





print("""

3) Alternate Symbol Triangle

*
##
***
####
*****

""")


for i in range(1, 6):

    if i % 2 != 0:
        print("*" * i)

    else:
        print("#" * i)



print("\n\n")





print("""

4) Binary Pattern

1
10
101
1010
10101

""")


for i in range(1, 6):

    for j in range(i):

        print(j % 2, end="")

    print()



print("\n\n")





print("""

5) Hollow Star Triangle

*
* *
*  *
*   *
* * * * *

""")


n = 5

for i in range(1, n+1):

    if i == 1:
        print("*")

    elif i == n:
        print("* " * n)

    else:
        print("*" + " " * (i-2) + "*")



print("\n\n")





print("""

6) Hollow Number Triangle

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

7) Hollow Repeated Number Triangle

1
22
3 3
4  4
55555

""")


n = 5

for i in range(1, n+1):

    for j in range(1, i+1):

        if i == n or j == 1 or j == i:
            print(i, end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""

8) Hollow Alphabet Triangle

A
AB
A C
A  D
ABCDE

""")


n = 5

for i in range(1, n+1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(chr(65+j), end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""

9) Hollow Small Alphabet Triangle

a
bc
d f
g  j
klmno

""")


ch = 97
n = 5

for i in range(1, n+1):

    temp = ch

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(chr(temp), end="")

        else:
            print(" ", end="")

        temp += 1

    ch = temp
    print()



print("\n\n")





print("""

10) Star Symbol Hollow Pattern

*
*#
*#*
*#*#
*#*#*

""")


n = 5

for i in range(1, n+1):

    for j in range(i):

        if j % 2 == 0:
            print("*", end="")

        else:
            print("#", end="")

    print()



print("\n\n")





print("""

11) Binary Hollow Pattern

1
10
1 1
1  0
10101

""")


n = 5

for i in range(1, n+1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(j % 2, end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""

12) Odd Number Sequence

1
123
12345
1234567
123456789

""")


for i in range(1, 10, 2):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

13) Pyramid Repeat Number

1
222
33333
4444444
555555555

""")


for i in range(1, 6):

    print(str(i) * (2*i-1))



print("\n\n")





print("""

14) Reverse Star Triangle

*****
****
***
**
*

""")


for i in range(5, 0, -1):
    print("*" * i)



print("\n\n")





print("""

15) Reverse Number Triangle

12345
1234
123
12
1

""")


for i in range(5, 0, -1):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

16) Reverse Repeated Number Triangle

55555
4444
333
22
1

""")


for i in range(5, 0, -1):

    print(str(i) * i)



print("\n\n")





print("""

17) Reverse Alphabet Triangle

ABCDE
ABCD
ABC
AB
A

""")


for i in range(5, 0, -1):

    for j in range(i):
        print(chr(65+j), end="")

    print()



print("""

1) Reverse Alphabet Repeat Triangle

EEEEE
DDDD
CCC
BB
A

""")


for i in range(5, 0, -1):

    print(chr(64+i) * i)



print("\n\n")





print("""

2) Reverse Hollow Star Pattern

*****
*  *
* *
**
*

""")


n = 5

for i in range(n, 0, -1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print("*", end="")

        else:
            print(" ", end="")

    print()


print("""

1) Reverse Hollow Alphabet Triangle

ABCDE
A  D
A C
AB
A

""")


n = 5

for i in range(n, 0, -1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(chr(65+j), end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""

2) Reverse Symbol Triangle

*****
####
***
##
*

""")


for i in range(5, 0, -1):

    if i % 2 != 0:
        print("*" * i)

    else:
        print("#" * i)



print("\n\n")





print("""

3) Reverse Hollow Repeated Number Triangle

55555
4  4
3 3
22
1

""")


n = 5

for i in range(n, 0, -1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(i, end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""

4) Reverse Number Sequence Pattern

123456
54321
1234
321
12
1

""")


patterns = [
    "123456",
    "54321",
    "1234",
    "321",
    "12",
    "1"
]

for i in patterns:
    print(i)



print("\n\n")





print("""

5) Increasing Star Pyramid

*
**
****
*******
***********

""")


stars = [1, 2, 4, 7, 11]

for i in stars:
    print("*" * i)



print("\n\n")





print("""

6) Continuous Alphabet Group Pattern

A
BCD
EFGHI
JKLMNOP

""")


groups = [
    "A",
    "BCD",
    "EFGHI",
    "JKLMNOP"
]

for i in groups:
    print(i)



print("\n\n")





print("""

7) Reverse Number Triangle

54321
5432
543
54
5

""")


for i in range(5, 0, -1):

    for j in range(5, 5-i, -1):
        print(j, end="")

    print()

print("""

1) Number Triangle

1
12
123
1234
12345

""")


for i in range(1, 6):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

2) Repeated Number Triangle

1
22
333
4444
55555

""")


for i in range(1, 6):

    print(str(i) * i)



print("\n\n")





print("""

3) Reverse Repeated Number Triangle

5
44
333
2222
11111

""")


for i in range(5, 0, -1):

    print(str(i) * (6-i))



print("\n\n")





print("""

4) Alphabet Triangle

A
AB
ABC
ABCD
ABCDE

""")


for i in range(1, 6):

    for j in range(i):
        print(chr(65+j), end="")

    print()



print("\n\n")





print("""

5) Binary Hollow Pattern

1
11
1*1
1**1
11111

""")


n = 5

for i in range(1, n+1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print("1", end="")

        else:
            print("*", end="")

    print()



print("\n\n")





print("""

6) Hollow Alphabet Triangle

A
AB
A_C
A__D
ABCDE

""")


n = 5

for i in range(1, n+1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(chr(65+j), end="")

        else:
            print("_", end="")

    print()



print("\n\n")





print("""

7) Binary Pattern

1
10
101
1010
10101

""")


for i in range(1, 6):

    for j in range(i):

        print(j % 2, end="")

    print()   


print("""

1) Number Triangle

1
12
123
1234
12345

""")


for i in range(1, 6):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

2) Repeated Number Triangle

1
22
333
4444
55555

""")


for i in range(1, 6):

    print(str(i) * i)



print("\n\n")





print("""

3) Reverse Repeated Number Triangle

5
44
333
2222
11111

""")


for i in range(5, 0, -1):

    print(str(i) * (6-i))



print("\n\n")





print("""

4) Alphabet Triangle

A
AB
ABC
ABCD
ABCDE

""")


for i in range(1, 6):

    for j in range(i):
        print(chr(65+j), end="")

    print()



print("\n\n")





print("""

5) Binary Hollow Pattern

1
11
1*1
1**1
11111

""")


n = 5

for i in range(1, n+1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print("1", end="")

        else:
            print("*", end="")

    print()



print("\n\n")





print("""

6) Hollow Alphabet Triangle

A
AB
A_C
A__D
ABCDE

""")


n = 5

for i in range(1, n+1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(chr(65+j), end="")

        else:
            print("_", end="")

    print()



print("\n\n")





print("""

7) Binary Pattern

1
10
101
1010
10101

""")


for i in range(1, 6):

    for j in range(i):

        print(j % 2, end="")

    print()


print("""

1) Reverse Number Triangle

12345
1234
123
12
1

""")


for i in range(5, 0, -1):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

2) Reverse Repeated Number Triangle

55555
4444
333
22
1

""")


for i in range(5, 0, -1):

    print(str(i) * i)



print("\n\n")





print("""

3) Reverse Hollow Number Triangle

12345
1__4
1_3
12
1

""")


n = 5

for i in range(n, 0, -1):

    for j in range(1, i+1):

        if i == n or j == 1 or j == i:
            print(j, end="")

        else:
            print("_", end="")

    print()



print("\n\n")





print("""

4) Reverse Hollow Repeated Number Triangle

55555
4__4
3_3
22
1

""")


n = 5

for i in range(n, 0, -1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(i, end="")

        else:
            print("_", end="")

    print()



print("\n\n")





print("""

5) Reverse Hollow Alphabet Triangle

ABCDE
A__D
A_C
AB
A

""")


n = 5

for i in range(n, 0, -1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print(chr(65+j), end="")

        else:
            print("_", end="")

    print()



print("\n\n")





print("""

6) Reverse Alphabet Triangle

ABCDE
ABCD
ABC
AB
A

""")


for i in range(5, 0, -1):

    for j in range(i):
        print(chr(65+j), end="")

    print()



print("\n\n")





print("""

7) Reverse Repeated Number Pattern

11111
2222
333
44
5

""")


for i in range(1, 6):

    print(str(i) * (6-i))



print("""

1) Star Pyramid

*
* *
* * *
* * * *
* * * * *

""")


for i in range(1, 6):

    for j in range(i):
        print("*", end=" ")

    print()



print("\n\n")





print("""

2) Spaced Number Triangle

1
1 2
1 2 3
1 2 3 4
1 2 3 4 5

""")


for i in range(1, 6):

    for j in range(1, i+1):
        print(j, end=" ")

    print()



print("\n\n")





print("""

3) Spaced Alphabet Triangle

A
A B
A B C
A B C D
A B C D E

""")


for i in range(1, 6):

    for j in range(i):
        print(chr(65+j), end=" ")

    print()



print("\n\n")





print("""

4) X Alphabet Pattern

X
X X
X__X
X___X
X X X X X

""")


n = 5

for i in range(1, n+1):

    for j in range(i):

        if i == n or j == 0 or j == i-1:
            print("X", end="")

        else:
            print("_", end="")

    print()



print("\n\n")





print("""

5) Odd Star Pyramid

*
***
*****
*******
*********

""")


for i in range(1, 6):

    print("*" * (2*i-1))



print("\n\n")





print("""

6) Odd Number Sequence Pattern

1
123
12345
1234567
123456789

""")


for i in range(1, 10, 2):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

7) Alphabet Growing Pattern

A
ABC
ABCDE
ABCDEEF
ABCDEFGHI

""")


patterns = [
    "A",
    "ABC",
    "ABCDE",
    "ABCDEEF",
    "ABCDEFGHI"
]

for i in patterns:
    print(i)

print("""

1) Hollow Star Pyramid

    *
   * *
  *___*
 *_____*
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
        print("*" + "_" * (2*i-3) + "*")



print("\n\n")





print("""

2) Number Pyramid

1
1 1
1 2 1
1 3 3 1
1 4 6 4 1

""")


rows = 5

for i in range(rows):

    num = 1

    for j in range(i+1):

        print(num, end=" ")

        num = num * (i-j) // (j+1)

    print()



print("\n\n")





print("""

3) Binary Hollow Pyramid

1
1*1
1***1
1*****1
111111111

""")


n = 5

for i in range(1, n+1):

    if i == 1:
        print("1")

    elif i == n:
        print("1" * (2*n-1))

    else:
        print("1" + "*" * (2*i-3) + "1")



print("\n\n")





print("""

4) Alphabet Hollow Pyramid

A
B B
C   C
D     D
EEEEEEEEE

""")


n = 5

for i in range(1, n+1):

    if i == n:
        print(chr(64+i) * (2*n-1))

    elif i == 1:
        print(chr(64+i))

    else:
        print(chr(64+i) + " " * (2*i-3) + chr(64+i))



print("\n\n")





print("""

5) Symbol Pyramid

#
*#*
**#**
***#***
****#****

""")


n = 5

for i in range(1, n+1):

    if i == 1:
        print("#")

    else:
        print("*" * (i-1) + "#" + "*" * (i-1))



print("\n\n")





print("""

6) Reverse Star Pyramid

*********
 *******
  *****
   ***
    *

""")


n = 5

for i in range(n, 0, -1):

    print(" " * (n-i), end="")
    print("*" * (2*i-1))



print("\n\n")





print("""

7) Reverse Symbol Pyramid

*****
 ***
  ***
   *
    *

""")


patterns = [
    "*****",
    " ***",
    "  ***",
    "   *",
    "    *"
]

for i in patterns:
    print(i)


print("""

1) Reverse Odd Number Pattern

123456789
1234567
12345
123
1

""")


for i in range(9, 0, -2):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

2) Reverse Alphabet Spaced Pattern

A B C D E
A B C D
A B C
A B
A

""")


for i in range(5, 0, -1):

    for j in range(i):
        print(chr(65+j), end=" ")

    print()



print("\n\n")





print("""

3) Reverse Repeated Odd Pattern

5 5 5 5 5
4 4 4 4
3 3 3
2 2
1

""")


for i in range(5, 0, -1):

    for j in range(i):
        print(i, end=" ")

    print()



print("\n\n")





print("""

4) Mixed Reverse Number Pattern

123456789
7
1    5
1 3
1

""")


patterns = [
    "123456789",
    "7",
    "1    5",
    "1 3",
    "1"
]

for i in patterns:
    print(i)



print("\n\n")





print("""

5) Plus Symbol Number Pattern

123456789
1+++++7
1+++5
1++5
1+3
1

""")


patterns = [
    "123456789",
    "1+++++7",
    "1+++5",
    "1++5",
    "1+3",
    "1"
]

for i in patterns:
    print(i)



print("\n\n")





print("""

6) X Pattern

x
xx
xxx
xxxx
xxx
xx
x

""")


for i in range(1, 5):

    print("x" * i)

for i in range(3, 0, -1):

    print("x" * i)



print("\n\n")





print("""

7) Number Diamond Pattern

1
12
123
1234
123
12
1

""")


for i in range(1, 5):

    for j in range(1, i+1):
        print(j, end="")

    print()


for i in range(3, 0, -1):

    for j in range(1, i+1):
        print(j, end="")

    print()


print("""

1) Number Diamond Pattern

1
12
123
1234
123
12
1

""")


for i in range(1, 5):

    for j in range(1, i+1):
        print(j, end="")

    print()


for i in range(3, 0, -1):

    for j in range(1, i+1):
        print(j, end="")

    print()



print("\n\n")





print("""

2) Hollow Number Triangle

1
12
1 3
1  4
1 2
1

""")


patterns = [
    "1",
    "12",
    "1 3",
    "1  4",
    "1 2",
    "1"
]

for i in patterns:
    print(i)



print("\n\n")





print("""

3) Star Diamond Pattern

    *
   ***
  * * *
 * * * *
  * * *
   ***
    *

""")


n = 4

for i in range(1, n+1):

    print(" " * (n-i), end="")

    for j in range(i):

        print("* ", end="")

    print()


for i in range(n-1, 0, -1):

    print(" " * (n-i), end="")

    for j in range(i):

        print("* ", end="")

    print()



print("\n\n")





print("""

4) Solid Star Diamond

    *
   ***
  *****
 *******
  *****
   ***
    *

""")


n = 4

for i in range(1, n+1):

    print(" " * (n-i), end="")
    print("*" * (2*i-1))


for i in range(n-1, 0, -1):

    print(" " * (n-i), end="")
    print("*" * (2*i-1))



print("\n\n")





print("""

5) Hollow Star Diamond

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

6) X Box Pattern

\\       /
 \\     /
  \\   /
   \\ /
   / \\
  /   \\
 /     \\
/       \\

""")


n = 8

for i in range(n):

    for j in range(n):

        if i == j:
            print("\\", end="")

        elif i + j == n - 1:
            print("/", end="")

        else:
            print(" ", end="")

    print()



print("\n\n")





print("""

7) Number Mirror Pyramid

1
212
32123
4321234
32123
212
1

""")


patterns = [
    "1",
    "212",
    "32123",
    "4321234",
    "32123",
    "212",
    "1"
]

for i in patterns:
    print(i)

print("""

1) Side Hollow Star Pattern

*       *
**     **
***   ***
**** ****
*********

""")


n = 5

for i in range(1, n+1):

    print("*" * i, end="")

    print(" " * (2*(n-i)-1), end="")

    print("*" * i)



print("\n\n")





print("""

2) Reverse Side Hollow Star Pattern

*********
**** ****
***   ***
**     **
*       *

""")


n = 5

for i in range(n, 0, -1):

    print("*" * i, end="")

    print(" " * (2*(n-i)+1), end="")

    print("*" * i)



print("\n\n")





print("""

3) Full Diamond Star Block

*********
**** ****
***   ***
**     **
*       *
**     **
***   ***
**** ****
*********

""")


n = 5

for i in range(n, 0, -1):

    print("*" * i, end="")

    print(" " * (2*(n-i)+1), end="")

    print("*" * i)


for i in range(2, n+1):

    print("*" * i, end="")

    print(" " * (2*(n-i)+1), end="")

    print("*" * i)



print("\n\n")





print("""

4) Number Diamond

1
2
3
4
123454321
4
3
2
1

""")


for i in range(1, 5):
    print(i)

for i in range(1, 6):
    print(i, end="")

for i in range(4, 0, -1):
    print(i, end="")

print()

for i in range(4, 0, -1):
    print(i)



print("\n\n")





print("""

5) Binary Diamond Pattern

1
101
10101
1010101
101010101
1010101
10101
101
1

""")


for i in range(1, 6):

    for j in range(i):
        print(j % 2 + 1 if j % 2 == 0 else 0, end="")

    print()


for i in range(4, 0, -1):

    for j in range(i):
        print(j % 2 + 1 if j % 2 == 0 else 0, end="")

    print()



print("\n\n")





print("""

6) X Star Pattern

*       *
 *     *
  *   *
   * *
    *
   * *
  *   *
 *     *
*       *

""")


n = 9

for i in range(n):

    for j in range(n):

        if i == j or i+j == n-1:
            print("*", end="")

        else:
            print(" ", end="")

    print()




