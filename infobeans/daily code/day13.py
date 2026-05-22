""" <-------------------->   List  <--------------->

hw :- find new list size ?? 


dynamic array is an array that  stores elements in continuos memory location it allows fast index access, automatically increase size when needed

*python list does not stores actual valuse directly insted it stores refences or pointers to objects , so that list can store different types of data in one list .

*python uses pointers because python list can store int, object, string and mix data values
* all the pointers will be kept in continuos memory block which hepls access elemnt quickly use index based retieval.
* when size becomes equal to some capacity then python resize the list it means python alllocates a new larger memory block it copies  the refernce of existing element to new memory(list) and delete old memory(list).


<<<<<<<<<<<- creating a list by []  ->>>>>>>>>>>>>>>>>
ex:-

l1=[10,"anshu",20.5,]  #list of mixed data
l2=[10,20,30]          #list of integers

print(l1)
print(l2)

<<<<<<<<<<<<<- using list constructor  ->>>>>>>>>>>>>>

 create a list form passing iterable means sting, tuple ,list etc

l= list("welcome")
print(l)
l2=list(12,14,"deepika")


<<<<<<<<<<<<<<<<<<- creating list by repeated element ->>>>>>>>>>>>>>>>>>>>
we cna use the multiplication operator to create a list with repeated items 

l=[2]*5
print(l)

<<<<<<<<<<<<<<<<- using range function  ->>>>>>>>>>>>>>>>>>>

it mostly use to create number list

l= list(range(5))


"""

l1=[10,"anshu",20.5,]  #list of mixed data
l2=[10,20,30]          #list of integers

print(l1)
print(l2)

l= list("welcome")
print(l)
l2=list[12,14,"deepika"]


l=[2]*5
print(l)

l= list(range(5))
print(l)


""" <<<<<<<<<<<<<<<-  accesing list elements  ->>>>>>>>>>>>>>>
li=[10,20,30,40,50,60]
print(li[0])
print(li[-1])
print(li[2:4])

<<<<<<<<<<<<<<<<-  accessing using loops ->>>>>>>>>>>>

l=[10,20,30,40,50,60,70]
for i in l:
    print(i)

l=[10,20,30,40,50,60]
i=0
while i < len(l):
      8



<<<<<<<<<<<<<<<-  using index based loop  ->>>>>>>>>>>>>>>

l=[10,20,30,40,50,60,70]
for i in range(len(l)):
    print(l[i])


<<<<<<<<<<<<<<-  accessing using slicing  ->>>>>>>>>>>>>

it is use to access multiple element at onces

l=[10,20,30,40,50,60,70]
print(l[1:5])
print(l[2:-1])
print(l[0:6:2])


""" 

li=[10,20,30,40,50,60]
print(li[0])
print(li[-1])
print(li[2:4])


l=[10,20,30,40,50,60,70]
for i in l:
    print(i)


l=[10,20,30,40,50,60,70]
for i in range(len(l)):
    print(l[i])

l=[10,20,30,40,50,60,70]
print(l[1:5])
print(l[2:-1])
print(l[0:6:2])



""" <<<<<<<<<<<-  adding element in list ->>>>>>>>>>>>>>

list is dynamic thats why we can add element any time after creating the list.

<<<<<<<<<<<< - append()  ->>>>>>>>>>>

this method add one element at the end of the list.

l=[10,20,30,40,50]
l.append(100)
print(i)

l=[]
for i in range(1,101):
    if i%2 ==0 :
        l.append(i)
print(l)


<<<<<<<<<<<<<- insert(index,value) function  ->>>>>>>>>>>
 it is used to add element at a specific index position

l=[10,20,30]
l.insert(2,"anshu")
print(l)



"""

l=[10,20,30,40,50]
l.append(100)
print(l)



l=[]
for i in range(1,101):
    if i%2 ==0 :
        l.append(i)
print(l)



l=[10,20,30]
l.insert(-1,"anshu")
print(l)




