print("""

1. Bank Customer Account Privacy System

Conditions:
- Display only last 4 digits
- Replace previous characters with *

Input:
123456789012

Output:
********9012

""")


acc = input("Enter account number: ")

masked = ""

for i in range(len(acc)):

    if i < len(acc) - 4:
        masked += "*"

    else:
        masked += acc[i]

print("Masked Account:", masked)



print("\n\n")





print("""

2. Corporate Employee Short ID Generator

Conditions:
- Take first character of every word
- Convert into uppercase

Input:
ajay singh thakur

Output:
AST

""")


name = input("Enter employee name: ")

result = ""

words = name.split()

for w in words:
    result += w[0].upper()

print("Employee Short ID:", result)



print("\n\n")





print("""

3. Smart Chat Message Cleaner

Remove extra spaces

Input:
Java    is    easy

Output:
Java is easy

""")


msg = input("Enter message: ")

result = ""
space = False

for ch in msg:

    if ch != " ":
        result += ch
        space = False

    else:

        if not space:
            result += " "
            space = True

print("Cleaned Message:", result.strip())



print("\n\n")





print("""

4. Instant Messaging Word Encryption System

Reverse every word separately

Input:
java is powerful

Output:
avaj si lufrewop

""")


msg = input("Enter message: ")

words = msg.split()

result = ""

for w in words:

    rev = ""

    for ch in w:
        rev = ch + rev

    result += rev + " "

print("Encrypted Message:", result)



print("\n\n")





print("""

5. Website URL Verification System

Conditions:
- Start with www
- End with .com

Input:
www.amazon.com

Output:
Valid Website

""")


url = input("Enter website: ")

if url.startswith("www") and url.endswith(".com"):
    print("Valid Website")

else:
    print("Invalid Website")



print("\n\n")





print("""

6. Advanced Student Registration Data Processing System

""")


code = input("Enter registration code: ")

alphas = ""
digits = ""

for ch in code:

    if ch.isalpha():

        ch = ch.lower()

        if ch not in alphas:
            alphas += ch

    elif ch.isdigit():
        digits += ch


alpha_list = sorted(alphas)
digit_list = sorted(digits, reverse=True)

result = ""

for ch in alpha_list:
    result += ch

for ch in digit_list:
    result += ch

print("Result:", result)

if len(digits) == 0:
    print("No Digits Found")



print("\n\n")





print("""

7. Advanced Smart Chat Compression Expansion System

""")


msg = input("Enter compressed message: ")

result = ""
count = 0

i = 0

while i < len(msg):

    if msg[i].isalpha():

        ch = msg[i].lower()

        if i+1 < len(msg) and msg[i+1].isdigit():

            num = int(msg[i+1])

            result += ch * num
            count += num

            i += 2

        else:
            i += 1

    else:
        i += 1

print("Expanded Message:", result)
print("Total Characters:", count)



print("\n\n")





print("""

8. SMART TEXT PROCESSING SYSTEM

""")

while True:

    print("""
===== Smart Text Processing System =====

1. Reverse Complete String
2. Reverse Every Word
3. Reverse Word Order
4. Exit
""")

    choice = int(input("Enter choice: "))


    if choice == 1:

        text = input("Enter string: ")

        chars = []
        symbols = []

        for i in range(len(text)):

            if text[i] in "@#$%":
                symbols.append((i, text[i]))

            else:
                chars.append(text[i])

        rev = ""

        for ch in chars:
            rev = ch + rev

        rev = list(rev)

        for pos, sym in symbols:
            rev.insert(pos, sym)

        result = ""

        for ch in rev:
            result += ch

        print("Output:", result)



    elif choice == 2:

        text = input("Enter string: ")

        words = text.split()

        result = ""

        for w in words:

            digit_found = False

            for ch in w:

                if ch.isdigit():
                    digit_found = True

            if digit_found:

                result += w + " "

            else:

                rev = ""

                for ch in w:
                    rev = ch + rev

                rev = rev.capitalize()

                result += rev + " "

        print("Output:", result)



    elif choice == 3:

        text = input("Enter string: ")

        words = text.split()

        unique = []

        for w in words:

            found = False

            for u in unique:

                if w.lower() == u.lower():
                    found = True

            if not found:
                unique.append(w)

        result = ""

        for i in range(len(unique)-1, -1, -1):

            result += unique[i] + " "

        print("Output:", result)



    elif choice == 4:

        print("Program Closed Successfully")
        break

    else:

        print("Invalid Choice")