# basic things just to remind thimgs 
# calculator  
a=int(input("enter a value1 :"))
b=int(input("enter a value2 :"))
op=input("enter the operation u want sum +\n substraction -\n multiplication * \n divison / \n") 
if (op == "+"):
    print("the sum of two number is",a+b)
elif(op=="*"):
    print("the multiplication of two number is",a*b)
elif(op=="-"):
    print("the subtraction of two number is",a-b)
elif(op=="/"):
    print("the divison of two number is :", a/b)
else:
    print("i love u")





# table of numbers 
print("the table of number")
a=int(input("enter a num"))
for k in range(10):
    print(a, "*", k+1,"=", a * (k+1) )








#while loop
i=int(input("enter a value"))
while (i < 100):
    i= i+1
    print(i)



    






# if else statement
a=int(input("enter a value"))
if(a>0):
    if(0<a<50):
        print("the number is bigger than 0 but smaller than 50")
    elif(50<a<100):
        print("the number is bigger than 50 and lesser than 100")
    else:
        print("the number is positive num which is big than 100")
elif(a<0):
    print("it is a negative number")
else:
    print("it is 0")




#even or odd number
b= int(input("enter a value"))
if(b%2==0):
    print("it is a even number")
else:
    print("it is a odd number")





# here we are going to use "break and continue ""
for k in range(18):
    if(k==10):
        break
    print("4 *", k+1,"=", 4 * (k+1) )


# continue
for k in range(18):
    if(k==10):
        continue
    print("4 *", k+1,"=", 4 * (k+1) )




# reverse string
str= input("enter a string")
print(str[::-1])






nums1 = [0,0,0,0,0,3,4]
m = 0
nums2 = [2,5,6]
n = 2
for i in range(len(nums1) - 1, m - 1, -1):
    nums1.remove(nums1[i])
print(nums1)
for i in range(len(nums2)):
    if i < n:
        nums1.append(nums2[i])
nums1.sort()
print(nums1)


s = "([])"
list1 = list(s)
for i in list1:
    for j in list1:
        for k in list1:
            if i != j  and j!=k and k!=i:
                if list1.count(i) ==  list1.count(j) == list1.count(k):
                    print("true")








# self diving number
a = 118
a1 = a
count = 0
while a1 > 0:
    num  = a1 % 10
    a1 = a1//10
    if a% num != 0:
        count = count + 1
if (count == 0):
    print("self dividing number")
else :
    print("wrong")

                
    

left = 1
right = 22
a = []
b = []
i = left
while i<= right:
    a.append(i)
    i = i + 1
print(a)
for num in a :
    if num%10 == 0:
        a .remove(num)
print(a)
for num in a:
    b = num
    count = 0
    while b > 0:
        n = b%10
        b = b//10
        if num % n != 0 :
            count = count + 1
    if (count == 0):
        b.append(num)
print(b)







data = [1, 2, 2, 2, 3, 2, 3]
count = 0
for i in range(len(data) - 1): 
    if data[i] == 2 and data[i+1] == 2: 
        count += 1 
print(count) 


k = 3
l = []
data = [1, 2, 2, 3, 4, 4, 4, 5, 6, 6, 6,4,6 ]
counts = []
current_number = None
current_count = 0
for number in data:
    if number == current_number:
        current_count += 1
    else:
        if current_number is not None:
            counts.append((current_number, current_count))
        current_number = number
        current_count = 1
if current_number is not None:
    counts.append((current_number, current_count))
for number, count in counts:
    if count >= k:
      l.append(number*count)
result = 0
if len(l) == 0:
    print(0)
if len(l) > 0:
    for k in l:
        result = result + k
print(result)





nums = [1,3,5,7]
a = []
b = []
for i in range(0,len(nums),1):
    if i %  2  == 0:
        a.append(nums[i])
sum1 = 0
for k in a:
    sum1 = sum1 + k
for i1 in range(0,len(nums),1):
    if i1 %  2  != 0:
        b.append(nums[i1])
sum2 = 0
for k1 in b:
    sum2 = sum2 + k1
print(sum1-sum2)

n = 13456
a = []
c=[]
w=[]
while n > 0:
    digit = n % 10
    n = n//10
    a.append(digit)
for i in range (len(a)):
    b = pow(10,i)*a[i]
    c.append(b)
while 0 in c:
    c.remove(0)
c.sort(reverse=True)
print(c)
for t in c :
    w.append(t)
w.sort(reverse=True)
print(w)





n = 2
w = 1
c = []
maxWeight = 3
a = n * n
for b in range (0,a+1,1) :
    if b*w <= maxWeight:
        c.append(b)
c.sort(reverse=True)
print(c[0])





list_of_dicts = [{'id': 26, 'val': 'a'}, {'id': 25, 'val': 'b'},{'id': 24, 'val': 'c'},{'id': 23, 'val': 'd'},{'id': 22, 'val': 'e'},{'id': 21, 'val': 'f'},{'id': 20, 'val': 'g'},{'id': 19, 'val': 'h'},{'id': 18, 'val': 'i'},{'id': 17, 'val': 'j'},{'id': 16, 'val': 'k'},{'id': 15, 'val': 'l'},{'id': 14, 'val': 'm'},{'id': 13, 'val': 'n'},{'id': 12, 'val': 'o'},{'id': 11, 'val': 'p'},{'id': 10, 'val': 'q'},{'id': 9, 'val': 'r'},{'id': 8, 'val': 's'},{'id': 7, 'val': 't'},{'id': 6, 'val': 'u'},{'id': 5, 'val': 'v'},{'id': 4, 'val': 'w'},{'id': 3, 'val': 'x'},{'id': 2, 'val': 'y'},{'id': 1, 'val': 'z'}]
s = "iiii"
b = []
c = []
d = []
s1 = list(s)
for i in range(len(s1)):
   values = [d['id'] for d in list_of_dicts if d['val'] == s1[i]]
   b.append(values)
print(b)
for k in b:
   c.append(k[0])
print(c)
result = 0
for j in range (len(c)):
    d.append((j+1)*c[j])
print(d)
for l in d:
    result = result + l
print(result)


nums = [999,19,199]
b = []
for i in nums :
    sum = 0
    while i > 0:
        digit = i%10
        sum = sum + digit
        i = i//10
    b.append(sum)
    b.sort()
print(b[0])







nums = [1,2]
a =[]
b =[]
c = []
for i in range(len(nums)):
    if i % 2 == 0:
        a.append(nums[i])
    if i%2 != 0:
        b.append(nums[i])
sum1 = 0 
sum2 = 0
for i in a:
    sum1 = sum1+i
for j in b:
    sum2 = sum2+j
print(sum1)
print(sum2)
sum3 = 0
if len(nums) > 2:
     for i in range(len(nums)):
          for j in range (len(nums)):
              if  i!=j and i-j != 1 and j-i != 1:
                c.append(nums[i]+nums[j])
c.sort(reverse = True)
for i in range(len(c)):
  if i == 0:
      sum3 = sum3 + c[i]
print(sum3)
print(max(sum1,sum2,sum3))





list_of_dicts = [{'id': 26, 'val': 'z'}, {'id': 25, 'val': 'y'},{'id': 24, 'val': 'x'},{'id': 23, 'val': 'w'},{'id': 22, 'val': 'v'},{'id': 21, 'val': 'u'},{'id': 20, 'val': 't'},{'id': 19, 'val': 's'},{'id': 18, 'val': 'r'},{'id': 17, 'val': 'q'},{'id': 16, 'val': 'p'},{'id': 15, 'val': 'o'},{'id': 14, 'val': 'n'},{'id': 13, 'val': 'm'},{'id': 12, 'val': 'l'},{'id': 11, 'val': 'k'},{'id': 10, 'val': 'j'},{'id': 9, 'val': 'i'},{'id': 8, 'val': 'h'},{'id': 7, 'val': 'g'},{'id': 6, 'val': 'f'},{'id': 5, 'val': 'e'},{'id': 4, 'val': 'd'},{'id': 3, 'val': 'c'},{'id': 2, 'val': 'b'},{'id': 1, 'val': 'a'}]
s = "iiii"
b = []
c = []
d = []
s1 = list(s)
for i in range(len(s1)):
   values = [d['id'] for d in list_of_dicts if d['val'] == s1[i]]
   b.append(values)
for k in b:
    c.append(k[0])
for i in c:
    a = str(i)
    d.append(a)
u = "".join(d)
k = 1
while k > 0:
    temp = 0
    for x in u:
        temp += int(x) 
    u = str(temp) 
    k -= 1
print(int(u) ) 




list_of_dicts = [{'id': 26, 'val': 'z'}, {'id': 25, 'val': 'y'},{'id': 24, 'val': 'x'},{'id': 23, 'val': 'w'},{'id': 22, 'val': 'v'},{'id': 21, 'val': 'u'},{'id': 20, 'val': 't'},{'id': 19, 'val': 's'},{'id': 18, 'val': 'r'},{'id': 17, 'val': 'q'},{'id': 16, 'val': 'p'},{'id': 15, 'val': 'o'},{'id': 14, 'val': 'n'},{'id': 13, 'val': 'm'},{'id': 12, 'val': 'l'},{'id': 11, 'val': 'k'},{'id': 10, 'val': 'j'},{'id': 9, 'val': 'i'},{'id': 8, 'val': 'h'},{'id': 7, 'val': 'g'},{'id': 6, 'val': 'f'},{'id': 5, 'val': 'e'},{'id': 4, 'val': 'd'},{'id': 3, 'val': 'c'},{'id': 2, 'val': 'b'},{'id': 1, 'val': 'a'}]
s = "iiii"
b = []
c = []
d = []
s1 = list(s)
for i in range(len(s1)):
   values = [d['id'] for d in list_of_dicts if d['val'] == s1[i]]
   b.append(values)
print(b)
for k in b:
    c.append(k[0])
print(c)
for i in c:
    a = str(i)
    print(a,type(a))
    d.append(a)
print(d)
u = "".join(d)
k = 3
a = int(u)
sum = 0
while k > 0:
    while a > 0:
        digit = a %10
        sum = sum + digit
        a = a//10
    a = sum
    k = k-1
print(sum)


nums = [1,100]
b = []
while len(nums) >= 2: 
        nums.sort(reverse = True)
        a = nums[0]+nums[-1]
        nums.remove(nums[0])
        nums.remove(nums[-1])
        print(a/2,nums)
        b.append(a/2)
print(b)
c = set(b)
print(c)
d = list(c)
print(len(d))


import math
a = 3.6
print(int(a))




nums=[94,65,82,40,79,74,92,84,37,19,16,85,20,79,25,89,55,67,84,3,79,38,16,44,2,54,58,94,69,71,14,24,13,21]
b=[]
result = 0
for i in range(len(nums)):
            if nums[i] % 6==0:
                b.append(nums[i])
print(b)
if len(b) == 0:
    print(0)
if  len(b) > 0:
    for j in range (len(b)):
            result = result + b[j]
a = (result/len(b))
print(a)
print(round(a))






a = 25
b = 30
c = []
count = 0
if a>b:
   for i in range(1,b+1):
        if b % i == 0:
              c.append(i)
   for j in  c:
        if a % j == 0:
             count = count + 1  
   print(c)    
   print(count)
c1=[]
count1 = 0
if b>a:
   for k in range(1,a+1):
        if a % k == 0:
              c1.append(k)
   for l in  c1:
        if b % l== 0:
             count1 = count1 + 1  
   print(c1)    
   print(count1)


time = "??:00"
hr, mn = time.split(':')  
print(hr)
print(hr[0])
if hr[0] == "?":
    for i in range (0,2):
          a=(hr.replace(hr[0],str(i)))
          print(a)





event1 = ["01:15","03:00"]
b = []
c = []
d=[]
for i in event1:
    print(i)
    a = i[0] + i [1]
    print(a)
    t = i[3] + i[4]
    b.append(int(a))
    c.append(int(t))
print(b,c)

nums = [4,4,2,4,3]
w = []
for i in range (len(nums)):
    for j in range (len(nums)):
        for k in range (len(nums)):
            if i < j < k and nums[i] != nums[j]  and nums[j] != nums[k] and nums[k] != nums[i]:
                w.append ([i,j,k])
print(w)   

print(len(w))







n = 1
a = []
for i in range (n+1):
    a.append(i)
print(a)
k = []
for j in a :
    if (j+1)*(j) == (j+n)*(n-j+1):
        k.append(j)
if len(k) == 0:
    print (-1)
if len(k)  != 0:
    print (k[0])




sentence="YLKzPzUaBSHQrOMAqWFBEhQLPYBedvbZVwzfjRHilYMMLLcWkQFokTdgotrcdPgooOTdRXccHQGNtYpDMXgWyuDISHEuceYYijBZedYWGpxVWjLjDRKdnMJQoOVSqGHkVxKYRCpEFYCSbqgxgNcAoSwqFOnJrRUJQOVRwSotKHomfLf fPCNwvalOiONrJVdGxkUguWGeUYjMnQsgpcEnFQgPaBdGlNCQVTdFlYHTPrregUjdEppQlPAyfKcfyEYcJImBFkNZqrKcpQKpuWyOpTmOsiAtqzFcHXMOwoKBqEwetYTfZugIghtIefXFFYhQDZmaDAifGaLvZJKfYnyZHtE ESCNORhNZJGsyqmhmQFPZxFaEpjcaNCrJoJZN NRkPhOefMyjXBMuVUUIM M M MmyfSXlcndjYwFKUXyCYlBdCCQFtStfmFtscXZXzZsMEobPBY"
a = sentence.split(" ")
print(a)
print(len(a))
print(a[0][0],a[-1][-1])
if a[0][0] == a[-1][-1]:
     count = 0
     for i in range(len(a)):
         for j in range (len(a)) :
              if i == j -1 and a[i][-1] == a[j][0]:
                  count = count + 1
     print(count)
     if len(a)-1 == count :
         print(True)
     else:
         print (False)
            
 