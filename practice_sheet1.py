 

''' problem 1'''
print("here we get the great number as a output")
def isgreat(a,b):
    if(a>b):
        print(a)
    elif(a==b):
        print("equal")
    else:
        print(b)    
i=int(input("enter a  value"))
i1=int(input("enter a value"))
isgreat(i,i1)
 
  
#even or odd number
''' problem 2''' 

print("here we get the number it is even or odd ")
a=int(input("enter a value"))
count=0
for i in range(2,a):   
    if(a%i==0):
        count=count+1
print(count)
if count==0:
    print("its a prime number")
else:
    print("it is not a prime number")       




''' problem 3'''
#sum of a series 0+2+4+6=12
print("sum of series  0 2 4 and more u want")
e=int(input("enter a value"))
sum=0
for i in range(0,e+1,2):
    sum+=i
print(sum)




   
'''problem 4'''
#sum of a series 
print("sum of series 0,1,2 and more u want")
f=int(input("enter a value"))
sum=0
for i in range(0,f+1):
    sum+=i
    mean = sum/f
print(sum)
print(mean)    




'''problem 4'''
# factorial for loop
a=int(input("enter a input to see its factorial"))
factorial = 1
if(a>0):
    for i in range(2,a+1):
        factorial = factorial*i
    print(factorial)
elif(a==0):
    print("1") 
else:
    print("wrong value") 





''' problem 5 '''
# factorial by while loop 
a= int(input("enter a value to see its factorial"))
factorial =1 
if(a>0):
    while(a>0):
        factorial = factorial * a
        a=a-1
    print(factorial)
elif(a==0):
    print("1")
else:
    ("wrong number")  






''' problem 4 '''
#  rev_num
num=int(input("enter a value to see its reverese num"))
n=num
rev_num=0
while(n>0):
    digit= n%10
    rev_num=rev_num*10+digit
    n=n//10
print(rev_num)  






''' problem 5'''
# harshad num 
num1= int(input("enter a number to see it is harshad number or not"))
n1=num1
sum = 0
while(n1>0):
    digit = n1%10
    sum= sum + digit
    n1=n1//10
print(sum)
if (num1%sum==0):
    print("harshad number")
else:
    print("no it is not")



'''problem 6'''
# prime number # 2,a 
i1=int(input("enter a num "))
condition = 0
for i in range(2,i1):
    if(i1%i==0):
        condition=condition+1
if(condition==0):
    print("it is a prime number")
else:
    print("it is a  even number")



'''problem 7'''
# reverse string
a = input("enter a string  to reverse it  ")
print(a[::-1])



'''problem 8'''
#armstrong number, 153 = 1+125+27
n=int(input("enter a number to see is it armstrong num or not "))
a=n
sum= 0
while(a>0):
    digit=a%10
    sum+=(digit*digit*digit)
    a=a//10 
print(sum)

if sum==n:
    print("it is a armstrongnumber")
else:
    print("error")


'''problem 9'''
#number reversal number 123 now 123%10=3 rev_num= 3 now 123//10=12 12%10=2 now rev_num=32 now num 12//10=1 digit = 1 32*10+1=321
i = int(input("enter a number to reverse it"))
rev_num = 0
while(i>0):
    digit=i%10
    rev_num=rev_num*10+digit
    i=i//10
print(rev_num)




'''problem 10'''
# recursion in function 
# factorial
a=int(input("enter a number to have its faactorial"))
def factorial(n):
     if(n>0):
         return n*factorial(n-1)
     elif(n==0 or n==1):
         return 1
     else:
         return "wrong"
print(factorial(a))


'''problem 11'''
# fibonacci number 
n= int(input("enter a  value for seeing fibonacci series"))  
print("0")
print("1")
if(n>1):
      curr=0
      prev1=0
      prev2=1
      for i in range(2,n):
        curr=prev1+prev2
        prev1 = prev2
        prev2=curr 
        print(curr)  



'''problem 12''' 
# exercise 2 
import time 
timestamp = time.strftime('%H:%M:%S')
print(timestamp)
hour=int(time.strftime('%H'))
print(hour)

if( 4< hour <= 12):
       print("good morning madam")
elif(12< hour <= 17):
       print(" good afternoon madam")
elif(17< hour <= 20):
       print("good evening madam") 
elif( 20< hour ):
       print("good night")
elif(0<= hour <4):
       print("good night")
else:
       print("nothing")



# problem 13
'''Original list:
[10, 20, 30, 40, 50, 60, 70, 80]'''
print("Reverse elements of the said list between index position 2 and 4")
list  = [10, 20, 30, 40, 50, 60, 70, 80]
list1=list[0:2]
list2=list[2:5]
list2.reverse()
list3=list[5:8]
print(list1+list2+list3)



# problem 14
'''Original list:
[10, 20, 50, 40, 30, 60, 70, 80]
Reverse elements of the said list between index position 6 and 7
[10, 20, 50, 40, 30, 60, 80, 70]'''
print("Reverse elements of the said list between index position 6 and 7")
list = [10,20,50,40,30,60,70,80]
list1=list[0:6]
list2= list[6:8]
list2.reverse()
print(list1+list2)



# problem 15
'''Original list:
[10, 20, 50, 40, 30, 60, 80, 70]
Reverse elements of the said list between index position 0 and 7
[70, 80, 60, 30,40,50,20,10]''' 

list=[10,20,50,40,30,60,80,70]
list.reverse()
print(list)
print("done")



#problem 16
#find  kth smallest element in list


list=[10,20,50,40,30,60,80,70]
list.sort()
print(list)
i=int(input("enter a num "))
print(f" the {i}th small number is {list[i-1]}")

for index,num in enumerate(list):
    print(index,num)



