print("""

1. Remove All Special Characters from a String

Online Banking Customer Data Cleaning System

Keep only:
- Alphabets
- Numbers
- Spaces

Input:
Deepika@@ Padukone!! 123

Output:
Deepika Padukone 123

""")


s = input("Enter string: ")

result = ""

for ch in s:

    if ch.isalpha() or ch.isdigit() or ch == " ":
        result += ch

s = result

print(s)



print("\n\n")





print("""

2. Reverse Sentence + Reverse Each Word

Secret Military Communication Decoder

Input:
Python is powerful

Output:
lufrewop si nohtyP

""")


s = input("Enter sentence: ")

words = s.split()

rev_words = []

for w in words:

    rev = ""

    for ch in w:
        rev = ch + rev

    rev_words.append(rev)

result = ""

for i in range(len(rev_words)-1, -1, -1):

    result += rev_words[i] + " "

s = result.strip()

print(s)



print("\n\n")





print("""

3. Find the First Non-Repeated Character

Railway Ticket Fraud Detection System

Input:
aabbccddefg

Output:
e

""")


s = input("Enter string: ")

found = False

for ch in s:

    count = 0

    for x in s:

        if ch.lower() == x.lower():
            count += 1

    if count == 1:

        print(ch)
        found = True
        break

if found == False:
    print("No non-repeated character found")



print("\n\n")





print("""

4. Find the Shortest Word in a Sentence

Telecom SMS Cost Optimization System

Input:
Python is very easy to learn

Output:
is

""")


s = input("Enter sentence: ")

words = s.split()

smallest = words[0]

for w in words:

    if len(w) < len(smallest):
        smallest = w

print(smallest)



print("\n\n")





print("""

5. Find the Number of Unique Characters in a String

Password Strength Analyzer

Input:
aabbccdde

Output:
5

""")


s = input("Enter string: ")

unique = ""

for ch in s:

    if ch not in unique:
        unique += ch

print(len(unique))



print("\n\n")





print("""

6. Find Occurrence of a Word in a String

Product Review Analysis System

Input Sentence:
iphone is good and iphone battery is strong

Word:
iphone

Output:
2

""")


sentence = input("Enter sentence: ")
word = input("Enter word: ")

words = sentence.split()

count = 0

for w in words:

    if w.lower() == word.lower():
        count += 1

print(count)



print("\n\n")





print("""

7. Remove Duplicate Words from a String

Voice Assistant Noise Correction System

Input:
hello hello how are are you

Output:
hello how are you

""")


s = input("Enter sentence: ")

words = s.split()

result = ""

used = []

for w in words:

    if w.lower() not in used:

        result += w + " "
        used.append(w.lower())

print(result.strip())



print("\n\n")





print("""

8. Find the Second Highest Repeating Character in a String

Social Media Trend Analysis System

Input:
aaabbbbccddeee

Output:
e

""")


s = input("Enter string: ")

s = s.replace(" ", "").lower()

highest = 0
second = 0

high_char = ""
second_char = ""

checked = ""

for ch in s:

    if ch not in checked:

        count = 0

        for x in s:

            if ch == x:
                count += 1

        if count > highest:

            second = highest
            second_char = high_char

            highest = count
            high_char = ch

        elif count > second and count != highest:

            second = count
            second_char = ch

        checked += ch


if second_char != "":
    print(second_char)

else:
    print("Second highest repeating character not found")