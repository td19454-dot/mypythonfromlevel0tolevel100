# problem 1
print("Twinkle, twinkle, little star, \n       How I wonder what you are!\n               Up above the world so high,\n               Like a diamond in the sky. " )
print ("Twinkle, twinkle, little star, \n       How I wonder what you are")
#problem 2
import math
r=float(input("enter the radius of circle"))
a=math.pi*r*r
print("the area of circle is:",a)
#problem 3
a=input("enter a string")
print("the reverse string is",a[::-1])
#problem 4
color_list = ["Red","Green","White" ,"Black"]
print(color_list[0],color_list[-1])
#problem 5
a=input("enter a value")
b=a+a
c=a+a+a
d=int(a)+int(b)+int(c)
print(d)
#problem 6
date_list=[11,12,2014]
print(date_list[0],"/",date_list[1],"/",date_list[2])
#problem 7
a=int(input("enter a number"))
b=int(input("enter another number"))
c=int(input("enter third number"))
d=int(input("enter fourth number"))
list=[]
list.append(a)
list.append(b)
list.append(c)
list.append(d)
print(list)
tuple =tuple(list)
print(tuple)
#problem 8
import time 
time = time.strftime("%H:%M:%S")
print("the current time is",time)
from datetime import date
today = date.today()
print("the current date is" ,today)  # Output: 2025-11-12
#problem 9
import sys
print(sys.version)
#problem 10
import os
filename = input("enter the file name with extension")
extension = os.path.splitext(filename)[1][1:]  # Remove the dot
print(extension)  # Output: pdf 
#problem 11
n=int(input("enter a value"))
if(n<=100):
    print("the number is within 100")
elif(100<n<=1000):
    print(("the numer is in between 100 and 1000 "))
elif(1000<n<=2000):
    print("the number is in between 1000 and 2000")
#problem 12
import math
a=int(input("enter the radius of sphere"))
sphere_volume=(4/3)*math.pi*(pow(a,3))
print("the volume of sphere is:",sphere_volume)
#problem 13 
a=int(input("enter a number"))
b=int(input("enter another number"))
c=int(input("enter third number"))
d=a+b+c
print("the sum of three numbers is:",d)
if(a==b==c):
    print("the sum is:",d*3)
#problem 14
n=int(input("enter a number"))
result = n-17
print("the difference is:",result)
if(n>17):
    print("the result is : ",result*2)
#problem 15
a=input("enter a string")
b = "is "
if (a[0]=="i" and a[1] =="s"):
    print(a)
else:
    print(b + a)
#problem 16
print(abs.__doc__)
print(sum.__doc__)
print(filter.__doc__)
#problem 17
import calendar
y = int(input("Input the year : "))
m = int(input("Input the month : "))
print(calendar.month(y, m))
#problem 18

print('''a string that you "don't" have to escape
This
is a ....... multi-line
heredoc string --------> example''')

#problem 19
a=int(input("enter date"))
b=int(input("enter month"))    
c=int(input("enter year"))
d=int(input("enter another date"))
e=int(input("enter second month"))  
f=int(input("enter second year"))
if (a>31 or d>31 or b>12 or e>12):
    raise ValueError("invalid date")
list=[]
list1=[]
list.append(a)
list.append(b)  
list.append(c)
list1.append(d)
list1.append(e)
list1.append(f)
print("the first date is:",list)
print("the second date is:",list1)
if(c>f):
    print("the day between  two date is:",(c-f)*365 + (b-e)*30 + (a-d))
elif(c==f and b>e):
    print("the day between two date is:",(b-e)*30 + (a-d))
elif(c==f and e>b):
    print("the day between two date is:",(e-b)*30 + (d-a))
elif(c==f and b==e and a>d):
    print("the day between two date is:",(a-d))
elif(c==f and b==e and d>a):
    print("the day between two date is:",(d-a))
else:
    print("the day between two date is:",(f-c)*365 + (e-b)*30 + (d-a))
#problem 20
num=int(input("enter a number"))
if num%2==0:
    print("it is a even number")
else:
    print("it is a odd nmber")
#problem 21
a=input("enter a string")
n=input("enter the number of times to repeat the string")
print(a*int(n))
#problem 22 
l =[1,2,22,4,4,4,5,4,3,5,6,7,8,9,7,6,5,4,3,2,1]
print(l.count(4))
#problem 23
a=input("enter a string")
n=input("enter the number of times to repeat the string")
if(len(a)>=2):
 b=a[0:2]
 print(b*int(n))
else:
    print(a*int(n))
# problem 24
a=input("enter a string")
if(a=="a" or a=="e"or a =="i" or a=="o" or a=="u"):
    print("it is a vowel")
elif(a=="A" or  a=="E" or a =="I"or a=="O" or a=="U"):
    print("it is a vowel")
else:
    print("it is not a vowel")
# problem 25
list3=[1,5,8,3]
a = int(input("enter a number"))
if a in list3:
    print("True")
else:
    print("False")
# problem 26
a=input("enter a string")
list=[]
b=int(input("enter the value"))
c=int(input("enter another value"))
d=int(input("enter third value"))
e=int(input("enter fourth value"))
list.append(b)  
list.append(c)
list.append(d)
list.append(e)
print(list)
print(a*list[0] )
print( a*list[1] )  
print( a*list[2]) 
print( a*list[3] )
# problem 26
a=input("enter a string")
list1 = [1,4,5,6,7,8,9]
result = ""
for i in list1:
     result = a*i
     print(result)
#problem 27
list = [20,30,40,50,80]
result= ""
for i in list:
    result= result+str(i)
print(result)
#problem 28
numbers = [    
    386, 462, 47, 418, 907, 344, 236, 375, 823, 566, 597, 978, 328, 615, 953, 345, 
    399, 162, 758, 219, 918, 237, 412, 566, 826, 248, 866, 950, 626, 949, 687, 217, 
    815, 67, 104, 58, 512, 24, 892, 894, 767, 553, 81, 379, 843, 831, 445, 742, 717, 
    958,743, 527
    ]
    
for num in numbers :
    if (num%2==0 and num>237):
      print(num)
# problem 29
color_list_1 = set(["White", "Black", "Red"])
color_list_2 = set(["Red", "Green"])
color_list3= color_list_1.difference(color_list_2)
print(color_list3)
# problem 30
b=int(input("enter the base  of triangle"))
h=int(input("enter the height of triangle"))
area= 0.5*b*h   
print("the area of triangle is:",area)
# problem 31
a=int(input("enter a num"))
b=int(input("enter other num") )
list=[]
list1=[]
if(a%b == 0 ):
    print("the gcd is",b)
elif(b%a==0):
    print("the gcd is ",a)
elif(b%a!=0 and b<a):
    for i in range (1,b):
        if (a%i==0 and b%i==0):
            list.append(i)
            list.sort(reverse=True)
    print(list[0])
elif(a%b!=0 and a<b):
    for i in range (1,a):
        if (a%i==0 and b%i==0):
            list.append(i)
            list.sort(reverse=True)
    print(list[0])
#problem 32
a=int(input("enter a num"))
b=int(input("enter other num") )
list=[]
list1=[]
if(a%b == 0 ):
    print("the lcm is",a)
elif(b%a==0):
    print("the lcm is ",b)
# incomplete



#problem 33
a=int(input("enter a value"))
b=int(input("enter a second value"))
c=int(input("enter third value"))
if(a==b or b==c or c==a or a==b==c):
    print("the sum is 0")
else:
    print("the sum is",a+b+c)
#problem 34
a=int(input("enter a value"))
b=int(input("enter a second value"))
sum = a+b
if 15<sum<20:
    print("the sum is 20")
else:
    print(sum)
# problem 35
a=int(input("enter a value"))
b= int(input("enter a second value"))
sum = a+b
diff= a-b
if(a==b or sum==5 or diff==5):
    print("true")
else:
    print("false")
#problem 36
a=78.09
b=44
c=type(a)
d=type(b)
if(c==d):
    print(a+b)
else:
    print(c,d)

def add_numbers(a, b):
    if not (isinstance(a, int) and isinstance(b, int)):
        return "Inputs must be integers!"
    return a + b
print(add_numbers(10, 20)) 
print(add_numbers(10, 20.23))
print(add_numbers('5', 6))     
print(add_numbers('5', '6'))   
# problem 37 
name = "Trisha Debnath"
age = 19
adress = "kolkata,bangalore"
print("Name: {}\nAge: {}\nAdress: {}".format(name, age, adress))
# problem 38
x=int(input("enter a value"))
y=int(input("enter a other value"))
sum = x+y
result = sum*sum
print("(",x,"+",y,")","^",2,"=",result)
# prooblem 39
amount = 10000
year = 7
rate = 3.5
result = amount + (amount*year*rate)/100
print(result)
amt = 10000
int = 3.5
years = 7
future_value = amt * ((1 + (0.01 * int)) ** years)
print(round(future_value, 2))

#problem 40
x1=int(input("enter the value of x1"))
x2=int(input("enter the value of x2"))
y1=int(input("enter the value of y1"))
y2=int(input("enter the value of y2"))
x=pow((x1-x2),2)
y=pow((y1-y2),2)
distance = pow((x+y),0.5)
print(distance)

# problem 41 
import os.path
print(os.path.isfile('main.txt'))
print(os.path.isfile('main.py'))

#problem 42
def oddpair(list):
 print("the original sequnces is :")
 list2=[]
 print(set(list))
 print("the distinct pair of number whose sequences is  odd number are :")
 list1=set(list)
 for a in list1 :
    for b in list1:
        if a!=b and (a*b)%2 !=0:
            print("(",a,"*",b,")",end=", ")
 print("\ntrue")
list = [1,89,9,7,8,9] 
oddpair(list)
#problem 43
a=int(input("enter a num"))
sum = 0
for i in range(1,a):
    sum = sum + i*i*i
print(sum)
#problem 44
list = [0, 10, 15, 40, -5, 42, 17, 28, 75] 
list.sort()
print("the small number is",list[0])
print("the largest number is",list[-1])
# problem 45
a=int(input("enter a num1 value"))
b=int(input("enter a num2 value"))
if(a%b==0):
    print("true")
elif(b%a==0):
    print("true")
else:
    print("false")
#problem 46
import os
print(os.path)
import sys
print(sys.path)
#problem 47
l=[1,8,9]
l1=(1,3,2)
l2={1,9,3}
print(type(l),type(l1),type(l2))
#problem 48
l="1"
l1=9
print(type(l),type(l1))
#problem 49
import struct
print(struct.calcsize("P") * 8)

# problem 50
# Define a function 'test' that checks if every consecutive sequence of zeroes is followed by a consecutive sequence of ones in a string 'str1'.
def test(str1):
    while '01' in str1:
        str1 = str1.replace('01', '')
    return len(str1) == 0
str1 = "01010101"
print("Original sequence:", str1)
print("Check if every consecutive sequence of zeroes is followed by a consecutive sequence of ones in the said string:")
print(test(str1))
str1 = "00"
print("\nOriginal sequence:", str1)
print("Check if every consecutive sequence of zeroes is followed by a consecutive sequence of ones in the said string:")
print(test(str1))
str1 = "000111000111"
print("\nOriginal sequence:", str1)
print("Check if every consecutive sequence of zeroes is followed by a consecutive sequence of ones in the said string:")
print(test(str1))
str1 = "00011100011"
print("\nOriginal sequence:", str1)
print("Check if every consecutive sequence of zeroes is followed by a consecutive sequence of ones in the said string:")
print(test(str1))

#problem 51
a = 1125
b=a%16
d=a//16
e=d%16
f=d//16
g=f%16
if(b==14):
    b="E"
elif(e==14):
    e="E"
elif(g==14):
    g="E"
elif(b==10):
    b="A"
elif(e==10):
    b="A"
elif(g==10):
    b="A"
elif(b==11):
    b="B"
elif(e==11):
    e="B"
elif(g==11):
    g="B"
elif(b==12):
    b="C"
elif(e==12):
    e="C"
elif(g==12):
    g="c"
elif(b==13):
    b="D"
elif(e==13):
    e="D"
elif(g==13):
    g="D"
elif(b==15):
    b="F"
elif(e==15):
    e="F"
elif(g==15):
    g="F"

print(F"{g}{e}{b}")
#problem 52
a=int(input("ennter a number"))
count = 0
b=0
if(a>0):
    while(a>=3):
     b= pow(a,1/3)
     a=b
     count = count+1
    print(count)
    
else:
    print("it is not a positive integer")
#problem 53
a=int(input("enter a number"))
list=[]
if (a>0):
 for i in range(a):
    list.append([a]*a)
 print(list)
else:
    print(list)
#problem 54
a=[1,3,4]
count =0
for i in a:
    for j in a:
        if(a.index(i)==a.index(j)-1 and i<j and i !=j):
            print(j)
            count = count+1
print(count)

def test(nums):
    return sum(nums[n] > nums[n-1] for n in range(1, len(nums)))
nums=[1,3,3,4,4]
print(test(nums))
#problem 55
a= [12,3,21]
sum=0
for i in a:
        j =i
        digit = j%10
        sum = sum +digit 
        j = j//10
        print(sum)
# 5 =  2*m + 1*n
m = 2
n = 1
total = 5
count = 0
for x in range(0,total+1):
    for y in range(0,total+1):
        if m * x + n * y == total :
            print (x,y)
            count = count + 1
print(count)


#problem 56
n = 4
if n <= 2:
    print( n ) 
num = [0] * (n + 1)
num[1] = 1
num[2] = 2  
for i in range(3, n + 1):
    num[i] = num[i-1] + num[i-2] 
print( num[n] )
 



[7,10,1,12,11,14,5,0]
a = []
start = 7
destination = 2
result1 = 0
result2 = 0
for i in range(start,destination):
    result1 = result1 + distance[i]
print(result1,a)
for j in range (destination):
    pass





distance=[7,10,1,12,11,14,5,0]
start= 7
destination =2
a = []
result1 = 0
result2 = 0
result3 = 0
result4 = 0
if destination > start:
    for i in range(start,destination):
            result1 = result1 + distance[i]     
    for j in distance :
                result2 = result2+j
    print(min(result1,result2-result1))
if destination < start:
    for k in range(destination,start):
            result3 = result3 + distance[k]
    for l in distance :
            result4 = result4+l
    print(min(result3,result4-result3))
  
l = [1,6,7]
l.insert(0,8)
print(l)




s = "Test1ng-Leet=code-Q!"
j = list(s)
m = []
for i in s :
    if 48<=ord(i)<=122:
        m.append(i)
b ="".join(m)
c = b[::-1]
d = list(c)
print(d)
for k in range(len(j)):
    if 33 <= ord(j[k])<47:
        d.insert(k,j[k])
print(d)
e = "".join(d)
print(e)

print(ord("z"))   



nums = [4,2,5,7]
d = [0]*len(nums)
print(d)
for i in range(len(nums)) :
    if (i%2 ==0 and nums[i]%2==0) or (i%2 != 0 and nums[i] %2 != 0):
        d.insert(i,nums[i])
print(d)
for j in nums:
    for i in range (len(nums)):
        pass







a="qwertyuiopQWERTYUIOP"
b="asdfghjklASDFGHJKL"
c="zxcvbnmZXCVBNM"
words = ["a","b"]

s = []
for i in range (len(words)):
    for j in words[i]:
        if j  not in b:
            s.append(words[i])
print(s)

w= []
for i1 in range (len(words)):
    for j1 in words[i1]:
        if j1  not in a:
            w.append(words[i1])
print(w)



x= []
for i2 in range (len(words)):
    for j2 in words[i2]:
        if j2  not in c:
            x.append(words[i2])
print(x)





l=[]
for k in words :
    if k not in s:
        l.append(k)
print(l)  

for k1 in words:
    if k1 not in w:
        l.append(k1)
print(l)


for k2 in words:
    if k2 not in x:
        l.append(k2)
print(l)

s1="122"
s2="122"
if s1==s2:
    print("true")



a = [1,2,3]
b=[1,2,3]
if a==b:
    print("i")




s = "paper"
t = "title"
s1 = list(s)
s2 = list(t)
a = []
b = []
for i in s1 :
    print(s1.count(i))
    a.append(s1.count(i))
print(a)
for j in s2:
    b.append(s2.count(j))
print(b)
if a==b:
    print(True)
if a!=b:
    print(False)

nums = [1,2,3,1]
for i in nums:
    if nums.count(i) > 1:
        a= nums.index(i)
        b= nums.index(i,a+1)
        print(a,b)



n = 10000
b=[]
for j in range (1,n//2+500):
    for k in range(1,n//2+500) :
        k1 = k
        j1 = j
        count = 0
        count1 = 0
        while j1 > 0:
            digit = j1 %10
            j1 = j1//10
            if digit == 0:
                count = count + 1
        while k1 > 0:
            digit1 = k1 %10
            k1 = k1//10
            if digit1 == 0:
                count1 = count1 + 1
        if k + j == n  and count==0 and count1==0 and j>k:
            b.append([k,j])                   
print(b[0])





b=[]
for j in range (1,n//2+500):
    for k in range(1,n//2+500) :
        k1 = k
        j1 = j
        count = 0
        count1 = 0
        while j1 > 0:
            digit = j1 %10
            j1 = j1//10
            if digit == 0:
                count = count + 1
        while k1 > 0:
            digit1 = k1 %10
            k1 = k1//10
            if digit1 == 0:
                count1 = count1 + 1
        if k + j == n  and count==0 and count1==0:
            b.append([k,j])                   
print(b[0])





