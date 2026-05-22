print("""

1. Email Username Validator

Conditions:
- Username should start with a letter
- Username can contain letters, digits, underscore (_)
- No spaces allowed
- Length should be between 5 and 12 characters

Input:
ajay_123

Output:
Valid Username

""")


username = input("Enter username: ")

flag = True

if len(username) >= 5 and len(username) <= 12 and username[0].isalpha():

    for ch in username:

        if not (ch.isalpha() or ch.isdigit() or ch == "_"):
            flag = False

        if ch == " ":
            flag = False

    if flag:
        print("Valid Username")

    else:
        print("Invalid Username")

else:
    print("Invalid Username")



print("\n\n")





print("""

2. Mobile Number Digit Counter

Input:
+91 98765-43210

Output:
Total digits: 12

""")


mobile = input("Enter contact number: ")

count = 0

for ch in mobile:

    if ch.isdigit():
        count += 1

print("Total digits:", count)



print("\n\n")





print("""

3. Word Counter in Complaint Message

Input:
Delivery was delayed again today

Output:
Total words: 5

""")


msg = input("Enter complaint: ")

words = 1

for ch in msg:

    if ch == " ":
        words += 1

print("Total words:", words)



print("\n\n")





print("""

4. Employee ID Validator

Conditions:
- ID must start with EMP
- Total length should be 8
- Remaining characters digits only

Input:
EMP10234

Output:
Valid Employee ID

""")


emp = input("Enter Employee ID: ")

flag = True

if emp.startswith("EMP") and len(emp) == 8:

    for ch in emp[3:]:

        if not ch.isdigit():
            flag = False

    if flag:
        print("Valid Employee ID")

    else:
        print("Invalid Employee ID")

else:
    print("Invalid Employee ID")



print("\n\n")





print("""

5. Palindrome Product Code Checker

Input:
MADAM

Output:
Palindrome Code

""")


code = input("Enter product code: ")

rev = ""

for ch in code:

    rev = ch + rev

if code.lower() == rev.lower():
    print("Palindrome Code")

else:
    print("Not a Palindrome Code")



print("\n\n")





print("""

6. Product Code Verification System

Conditions:
- Ignore spaces
- Ignore case sensitivity

Input:
Dormitory
Dirty Room

Output:
Both Product Codes are Matching

""")


code1 = input("Enter first product code: ")
code2 = input("Enter second product code: ")

c1 = ""
c2 = ""

for ch in code1.lower():

    if ch != " ":
        c1 += ch

for ch in code2.lower():

    if ch != " ":
        c2 += ch

s1 = sorted(c1)
s2 = sorted(c2)

if s1 == s2:
    print("Both Product Codes are Matching")

else:
    print("Codes are Not Matching")



print("\n\n")





print("""

7. Smart City Citizen Information Formatter

Convert first character of every word into uppercase
Do not use title()

""")


text = input("Enter citizen information: ")

result = ""
new_word = True

for ch in text:

    if new_word and ch.isalpha():

        result += ch.upper()
        new_word = False

    else:

        result += ch

    if ch == " ":
        new_word = True

print("Formatted Information:")
print(result)



print("\n\n")





print("""

8. Airport Passenger Name Formatting System

Convert first character of every word into uppercase
Do not use title()

""")


text = input("Enter passenger details: ")

result = ""
new_word = True

for ch in text:

    if new_word and ch.isalpha():

        result += ch.upper()
        new_word = False

    else:

        result += ch

    if ch == " ":
        new_word = True

print("Formatted Details:")
print(result)