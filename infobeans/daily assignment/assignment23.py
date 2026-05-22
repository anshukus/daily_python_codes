print("""

1. Find the Longest Substring Without Repeating Characters

Cybersecurity Session Tracking System

Input:
abcabcbb

Output:
abc

""")


s = input("Enter string: ")

longest = ""

for i in range(len(s)):

    temp = ""

    for j in range(i, len(s)):

        if s[j] not in temp:
            temp += s[j]

        else:
            break

    if len(temp) > len(longest):
        longest = temp

print(longest)



print("\n\n")





print("""

2. Find the Most Frequently Occurring Word

News Channel Keyword Analyzer

Input:
india won the match and india created history

Output:
india

""")


s = input("Enter sentence: ")

words = s.split()

max_count = 0
max_word = ""

checked = []

for w in words:

    if w not in checked:

        count = 0

        for x in words:

            if w.lower() == x.lower():
                count += 1

        if count > max_count:
            max_count = count
            max_word = w

        checked.append(w)

print(max_word)



print("\n\n")





print("""

3. Replace Consecutive Duplicate Characters with Single Character

Data Compression System

Input:
aaabbbccccdddaa

Output:
abcda

""")


s = input("Enter string: ")

result = ""

for i in range(len(s)):

    if i == 0 or s[i] != s[i-1]:
        result += s[i]

print(result)



print("\n\n")





print("""

4. Find All Characters with Maximum Frequency

Website Traffic Analysis System

Input:
aabbbccddd

Output:
b d

""")


s = input("Enter string: ")

max_freq = 0

for ch in s:

    count = 0

    for x in s:

        if ch == x:
            count += 1

    if count > max_freq:
        max_freq = count


printed = ""

for ch in s:

    count = 0

    for x in s:

        if ch == x:
            count += 1

    if count == max_freq and ch not in printed:

        print(ch, end=" ")
        printed += ch



print("\n\n")





print("""

5. Cybercrime Log Analysis System

Find Last Repeating Character

Input:
abccdbefga

Output:
a

""")


s = input("Enter string: ")

last = ""

for ch in s:

    count = 0

    for x in s:

        if ch == x:
            count += 1

    if count > 1:
        last = ch

if last != "":
    print(last)

else:
    print("No repeating character found")



print("\n\n")





print("""

6. AI Voice-to-Text Correction System

Remove duplicate words

Input:
hello hello team team meeting meeting started

Output:
hello team meeting started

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

7. Customer Feedback Analysis System

Count frequency of every word

Input:
delivery was fast and delivery service was good

""")


s = input("Enter sentence: ")

words = s.split()

checked = []

for w in words:

    if w.lower() not in checked:

        count = 0

        for x in words:

            if w.lower() == x.lower():
                count += 1

        print(w, ":", count)

        checked.append(w.lower())



print("\n\n")





print("""

8. AI Chat Moderation System

Find First Palindrome Word

Input:
madam and arun went to level racecar station

Output:
madam

""")


s = input("Enter sentence: ")

words = s.split()

found = False

for w in words:

    rev = ""

    for ch in w:
        rev = ch + rev

    if w.lower() == rev.lower():

        print(w)
        found = True
        break

if found == False:
    print("No palindrome word found")