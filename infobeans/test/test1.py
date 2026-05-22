print("<------------ This is the test  date:- 27/04/2026  ----------->")
print("\n \n \n ")

#---------- Problem -1 --------------

try:
   
   t_id=int(input("Enter the transaction id :"))
   temp=t_id
   
   rt_id=0
   for i in str(t_id):

         digit= t_id%10
         rt_id = rt_id*10 + digit
         t_id =t_id//10
   
   print("Reverse",rt_id)
   if temp - rt_id >0:
       abs_d= temp - rt_id
   else:
       abs_d= rt_id - temp

   print("Difference :",abs_d)
   count= len(str(abs_d))
   print("digits =",count,"verified")
   
   if abs_d == 0:
       print("Perfect Match")
   elif abs_d%9==0:
       print("Verified")
   else:
       print("Rejected")



except Exception as e:
   print(e)


#-----------problem 2------




   
    
  
    
    
    
    






