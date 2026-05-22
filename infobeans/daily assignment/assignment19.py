print("""

1. Vowel Counter in Customer Feedback

A company wants to analyze customer feedback messages by counting how many vowels are present in the feedback.

Input: Enter feedback message: Hello Customer Service
s
Output: Total vowels: 8

""")


msg = input("Enter feedback message: ")

count = 0

for ch in msg.lower():

    if ch in "aeiou":
        count += 1

print("Total vowels:", count)



print("\n\n")





print("""

2. Space Counter in Chat Messages

A chat application wants to calculate how many spaces are used in a message.

Input: Enter chat message: Good morning everyone how are you

Output: Total spaces: 5

""")


msg = input("Enter chat message: ")

count = 0

for ch in msg:

    if ch == " ":
        count += 1

print("Total spaces:", count)



print("\n\n")





print("""

3. Character Occurrence Checker in Product Review

An e-commerce website wants to know how many times a particular character appears in a product review.

Input: Enter product review: this product is really good
Enter character to check: o

Output: Character 'o' occurs: 4 times

""")


review = input("Enter product review: ")
ch = input("Enter character to check: ")

count = 0

for i in review.lower():

    if i == ch.lower():
        count += 1

print("Character", "'" + ch + "'", "occurs:", count, "times")



print("\n\n")





print("""

4. Consonant Counter in Student Name Record

A school management system wants to count how many consonants are present in student names.

Input: Enter student name: Ajay Singh Thakur

Output: Total consonants: 11

""")


name = input("Enter student name: ")

count = 0

for ch in name.lower():

    if ch.isalpha():

        if ch not in "aeiou":
            count += 1

print("Total consonants:", count)



print("\n\n")





print("""

5. Advanced Password Security Checker

Conditions:
- Start with uppercase letter
- End with digit
- At least 2 digits
- At least 1 special character
- No spaces
- Length between 8 and 15

Input: Python@45

Output: Secure Password

""")


password = input("Enter password: ")

digit_count = 0
special_count = 0
space_count = 0

specials = "@#$%&*"

for ch in password:

    if ch.isdigit():
        digit_count += 1

    if ch in specials:
        special_count += 1

    if ch == " ":
        space_count += 1


if (
    password[0].isupper()
    and password[-1].isdigit()
    and digit_count >= 2
    and special_count >= 1
    and space_count == 0
    and 8 <= len(password) <= 15
):
    print("Secure Password")

else:
    print("Invalid Password")



print("\n\n")





print("""

6. Railway Ticket PNR Analyzer

Conditions:
- Start with PNR
- Length = 12
- Remaining characters digits

Input:
PNR123456789

Output:
Valid PNR Number

""")


pnr = input("Enter PNR: ")

flag = True

if pnr.startswith("PNR") and len(pnr) == 12:

    for ch in pnr[3:]:

        if not ch.isdigit():
            flag = False

    if flag:
        print("Valid PNR Number")

    else:
        print("Invalid PNR Number")

else:
    print("Invalid PNR Number")



print("\n\n")





print("""

7. Vehicle Number Plate Checker

Conditions:
- First 2 characters alphabets
- Next 2 digits
- Total length 10

Input:
MP04AB1234

Output:
Valid Vehicle Number

""")


vehicle = input("Enter vehicle number: ")

if (
    len(vehicle) == 10
    and vehicle[0:2].isalpha()
    and vehicle[2:4].isdigit()
):
    print("Valid Vehicle Number")

else:
    print("Invalid Vehicle Number")