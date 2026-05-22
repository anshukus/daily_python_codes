"""1. Hello & Name Printer
Write a program to print:
Hello
Your Name"""

print("""Hello 
i am Anshu """)


"""2. Menu Display
Write a program to display:
=== Welcome to Coffee Shop ===
1. Espresso     $3
2. Latte        $4
3. Cappuccino   $5
=============================="""

print("""
=== Welcome to Coffee Shop ===
1. Espresso     $3
2. Latte        $4
3. Cappuccino   $5
==============================""")


"""3. Resume Format
Write a program to display:
=== Resume ===
Name       : Alice Johnson
Email      : alice@example.com
Skills     :
  - Java
  - HTML & CSS
  - Problem Solving
Experience : 2 years at XYZ Ltd."""

print("""
3. Resume Format
Write a program to display:
=== Resume ===
Name       : Alice Johnson
Email      : alice@example.com
Skills     :
  - Java
  - HTML & CSS
  - Problem Solving
Experience : 2 years at XYZ Ltd.""")


"""4. Star Pattern(without loop)
Write a program to print:
***
***
***"""

print("""
4. Star Pattern(without loop)
Write a program to print:
***
***
***""")

"""5. Special Characters
Write a program to print:
@ # $ % ^ & *
"""

print("""
5. Special Characters
Write a program to print:
@ # $ % ^ & *
""")

"""6. Print User Details
Take input:
- Name
- Age
- City
Display them properly."""

name,age,city=input("enter your name ,age and city :").split()
age=int(age)
print("Name is {} \nAge is {} \nCity is {}".format(name,age,city))

"""7. Full Name Display
Take first name and last name as input and display:
Full Name: John Doe"""

name,age,city=input("enter name,age and city :").split()
Age=int(age)
print("my name is ",name,"\nmy age is ",Age,"\nmy city is ",city)

"""8. Simple Input Display
Take two numbers as input and print them on separate lines."""

name,surname=input("enter name and surname:").split()
print("Full Name:",name,surname)

"""9. Three Inputs Display
Take three values from user and print each on new line.
"""

num1,num2=map(int,input("enter first number and second number:").split())
print(num1,num2,sep="\n")

"""10. Input and Echo
Take input from user and print:
You entered: <input>"""

num1,num2,num3=map(int,input("enter first number and second number:").split())
print(num1,num2,num3,sep="\n")

"""11. Greeting Message
Take name as input and print:
Hello <name>
Welcome to Python"""

name=input("enter your name:")
print(f"Hello {name} \nWelcome to python ")

"""12. Favorite Things
Take input:
- Favorite food
- Favorite color
Display:
I like <food> and my favorite color is <color>"""

food,color=input("Enter your favorite food and color:").split()
print(f"I like {food} and my favorite color is {color}")

"""13. College Details
Take input:
- College Name
- Course
- Year
Display in proper format."""

College_Name,Course,Year=input("Enter college name ,course and year:").split()
Year=int(Year)
print(f"College Name:{College_Name} \nCourse:{Course} \nYear:{Year}")

"""14. Email Display
Take email as input and print:
Your email is: <email>"""

Email=input("Enter your email:")
print(f"Your Email is :{Email}")

"""15. Bio Data
Take input:
- Name
- Age
- Phone
Display:
--- Bio Data ---
Name  :
Age   :
Phone :"""

name,age,phone=input("Enter your name .age and phone:").split()
age=int(age)
phone=int(phone)
print(f"--Bio Data--\nName {name} \nAge {age} \nPhone {phone}")
