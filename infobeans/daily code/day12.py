
""" <--------------> rsplit()   <------------->
in python r split is an string method that split the string from right side 


<------->  center  <------------>  
center method is used to alin the center of the specify the width by adding poading characters on both the side 

"""
# rsplit()

str="python java react ok samjh gaya"
result = str.rsplit(" " ,2)
print(result)


# center()

str1="python"
result=str1.center(20)
result1=str1.center(20,"*")
print(result)
print(result1)



""" <---------------> ljust <------------>
it is used to aline a string to the left side by adding padding character to the right side 


"""


str1="python"
result=str1.ljust(20)
result1=str1.ljust(20,"*")
print(result)
print(result1)

# <------------>   rjust  <----------->


str1="python"
result=str1.rjust(20)
result1=str1.rjust(20,"*")
print(result)
print(result1)


""" <-------------->  dir()    <---------------> 

 it is a preddefine funtion it is used to list all proprties and methods of an object


these are special magic method which are use internaly by python

['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', 'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill']

"""


str1="python"
result=dir(str1)
print(result)

"""<------------>  startswith()  <----------->

it is used to check string starts with specific substring or not 

<------------>  endswith()  <----------->

it is used to check string ends with specific substring or not 

"""
str1="python"
result=str1.startswith("py")
print(result)


str1="python hello"
result=str1.endswith("llo")
print(result)

""" <-----------> format() method  <------------>

this methon used to insert value into a string dynamically by replacing place holder


<--------> sorted() <---------->

in pyhton when we use sorted method then it break the string into character and arrange them in alphabatical order


"""

name = "anshu"
age =21

print("my name is {} and age {}".format(name,age))

# using index   

name1 = "anshu"
age =21
name2="gyanendra"

print("my name is {2} and age {1} second {0}".format(name2,age,name1))

print("my name is {name1} and age {age} second {name2}".format(name2="gyanendra",age=21,name1="anshu"))


str1="PyThon @ hel$lo"
result="".join(sorted(str1))
print(result)


str = input("Enter the string :")

i =0
while i<len(str):
     print(str[i])
     i +=1



i= len(str)-1
while i >= 0:
      print(str[i])
      i -= 1

i= -1
while i >= -len(str):
      print(str[i])
      i -= 1
n= len(str)
for i in range(len(str)):
     print(str[i])

for i in range(n-1,-1,-1):
     print(str[i])


# write a pgm to convetr first character of every word 
"""  ord("a") -32 = A
     ord("A") +32 = a
     ord("B") +32 = b
     
"""

print(ord("a"))
print(ord("1"))
print(ord("A"))


#   hw pass all the test cases

str2 = input ("enter the string :")
result =""

i=0
while i<len(str2):
      if i==0 or str2[i-1] == " " :
       
           upper = ord(str2[i]) -32
           result = result + chr(upper)
      else :
           result =result + str2[i]
      i +=1

print(result)


result =""
words = str2.split()
for w in words:
   result = result + w.capitalize()+" "
print(result)


result = str2.title()
print(result)


""" wap to check two strings are anagrams 
Ex :-

care 
race

number of character should be same 
charecter should be prsent in both word 

"""

char1= input("Enter the first word :")
char2= input("Enter the second word :")


if len(char1) == len(char2):

  if sorted(char1) == sorted(char2):
     print("anagram")
  else:
    print("not anagram")
else:
    print("anagram nahi hai ")


if len(char1) != len(char2):
     print("not anagagram")

else:


   f=1
   for  ch in char1:

        if char1.count(ch)!=char2.count(ch):
              f =0
              break
   if f==1:
        print("anagram")
   else:
        print("not anagram ")

























