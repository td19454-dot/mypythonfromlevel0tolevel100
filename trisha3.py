def func():
    print("you are pretty")
if __name__=="__trisha3__":
     func()



num = 12
count = 0
if num == 2 or num == 4 or num==9 :
     print("true")
else:
    for i in range(1,num//4+1):
         if i * i == num:
              count = count +1
    if count == 1:
          print("true")  
    if count == 0:
         print("false")      


s="leetcode"


count = 0
a = []
for i in range(len(s)):
    if s.count(s[i]) == 1:
            count  = count + 1
if count == 0:
    print(-1)
if count != 0:
    for i in range(len(s)) :
        if s.count(s[i])==1:
             print((s.index(s[i])))




s = "ab"
t = "baab"


t1 = list(t)

for i in t:
     if i not in s:
          print(i)
          t1.remove(i)
print(t1)
t2="".join(t1)
print(t2)
if t2 == s:
     print (True)
if t2 != s:
     print( False)




count = 0
for k in t1:
     if k  in s1:
          count = count + 1
if count == len(s):
     print("true")
if count != len(s):
     print("false")







s = "ck077"
a = ["0","1","2","3","4","5","6","7","8","9"]
b = []
for i in a:
     if i in s:
          print(i)
          b.append(i)




b.sort(reverse = True)
print(b)
print(b[1])
if len(b)==1 or len(b)==0:
     print(-1)
if len(b)>1:
     print((b[1]))







     
s1="acac"
s2 = "acbb" 

if s1==s2:
     print(True)
if s1!=s2:
     count1 = 0
     for i in s1:
          if i in s2:
               if s1.count(i) != s2.count(i):
                    count1 = count1 + 1
     print(count1)
     if count1 != 0:
          print(False)
     if count1 == 0:      
          count =0         
          list1  = list(s1)  
          list2 = list(s2)
          for i in range(len(list1)):
                  if list1[i] == list2[i]:
                       count = count + 1
          print(count)        
          if count == len(s1)-2:
               print(True)
          if count != len(s1)-2:
               print(False)



sentence = "thequick"
a =[]
b = []
count = 0
for i in sentence :
     a.append(ord(i))
a.sort(reverse = True)
print(a)
for i in range(97,123):
     b.append(i)
print(b)
for i in b:
     if i not in a:
          count = count + 1
if (count == 0):
     print (True)
else :
     print(False)





nums =[1,2,3,4,5]
target = 5
start = 3
a = []
t = []
for i in range(len(nums)) :
    if nums[i] == target:
         a.append(i)
print(a)  
for j in a:
     if j <  start or j==start  :     
          b = start-j
          t.append(b)
print(t)
for k in a:
     if k > start :
          c = k - start
          t.append(c)
print(t)         
t.sort()
print(t[0])



num = 35427