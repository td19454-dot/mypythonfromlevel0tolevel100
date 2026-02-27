# dsa
nums = [7,7,7,7]
a = []
b = []
for i in range(len(nums)):
    a.append(nums[i])
    a.sort()    
print(a)
for j in nums:
    if j in a:
        b.append(a.index(j))
print(b)



num = 1248
n = num
count = 0
while n > 0:
    digit = n%10
    n = n//10
    if digit != 0:
         if num % digit == 0 :
             count = count + 1
print(count)



n = 4421
num = n
result = 1
sum = 0
while num > 0:
    digit  = num%10
    num = num//10
    sum = sum + digit
    result = result * digit
print(result - sum)





candies = [2,3,5,1,3]
a = []
b = []
for j in candies:
    a.append(j)
print(a)
a.sort(reverse=True)
print(a[0])
extraCandies = 3
count = 0
for i in candies:
    if i + extraCandies >= a[0]:
        b.append(True)
    if i + extraCandies < a[0]:
        b.append(False)
print(b)
    



'''in dsa there is a best case there is a worst case and an average case'''
# o(n) worst case theta(n/2) avg case
'''constatnt time complexity'''
for i in range(10):
    print(i)
'''quadretic time complexity'''
for i in range(10):
    for j in range(10):
        print(i,j)

'''logethermetic time complexity'''
i = 1
n = 100
while i <=n:
    print(i )
    i = i*2
'''llinearithmetic time complexity'''



prev1 = 0
prev2 = 1
prev3 = 1
n = 25
for i in range (3,n+1):
    curr = prev1 + prev2 + prev3
    prev1 = prev2
    prev2 = prev3
    prev3 = curr
print(curr)



# gcd
n1 = 21
n2 = 12
a = []
b = []
if n1%n2 == 0:
    print(n2)
if n2%n1 == 0:
    print(n1)
if n2%n1 != 0 and n1%n2 != 0:
       for i in range (1,n1+1):
             if n1%i == 0:
                
                a.append(i)
       for i1 in range (1,n2+1):
               if n2%i1 == 0:
                
                b.append(i1)
       print(a,b)
       result = 1
       for i in a:
           if i in b:
               result = result*i
       print(result)



# with recursion
def gcd(a,b):
    if b == 0:
        return a
    return gcd(b,a%b)
print(gcd(12,21))
def lcm(a,b):
    return (a*b/gcd(a,b))
print(lcm(21,12))
    


# lcm
n1 = 21
n2 = 12
a = []
b = []
if n1%n2 == 0:
    print(n1)
if n2%n1 == 0:
    print(n2)
if n2%n1 != 0 and n1%n2 != 0:
       for i in range (1,n1+1):
             if n1%i == 0:   
                a.append(i)
       for i1 in range (1,n2+1):
               if n2%i1 == 0:   
                b.append(i1)
       print(a,b)
       result = 1
       for i in a:
           if i in b:
               result = result*i
       print((n1*n2)/(result))




# extebnd in list
list1 = [1,2,3,4]
list2 = [1,3,4]
list1.extend(list2)
print(list1)
'''pop remove the eliment and it takes it index'''
list1.pop(0)
print(list1)
# copy
list1 = [1,2,3,4]
list2 = list1.copy()
list2.append(9)
print(list1,list2)






#order
print(ord('a'))

# string 
n = " shubham love me "
print(n.upper())
print(n.lower())
print(n.capitalize())
print(n.replace("m","i"))
print(n.startswith("s"))
print(n.endswith("e"))
print(n.index("h"))
print(list(n.strip()))
print(n.split(" "))
list1 = ["l","o","v","e"]
name="".join(list1)
print(name)



s = "the sky is   blue "
a = s.strip()
b = a.split(" ")
c=[i for i in b if i.strip()]  
c.reverse()
a =""
for i in c:
     a = a+i+" "
print(a.strip())



address = "1.1.1.1"
print(address.replace(".","[.]"))

s = "0p"
a=s.lower()
ans=""
for i in a :
     if 97<=ord(i)<=122 or 48<=ord(i)<=57:
          ans = ans + i
print(ans,ans[::-1])
if ans == ans[::-1] :
     print(True)     







nums = [3,1,2,10,1]
sum = 0
a = []
for i in range(len(nums)):
    sum = sum+nums[i]
    a.append(sum)
    print(sum)
print(a)
head = [1,1,1,1,1,1,1]
set1 = set(head)
list1 = list(set1)
print(list1)



nums = [1,1,2]
a = []
b = []
for i in range(len((nums))):
      if nums.count(nums[i]) == 1:
           b.append(nums[i])
      if nums.count(nums[i]) > 1:
           a.append(nums[i])
print(b,a)
for i in a:
    if i not in b:
        b.append(i)
print(b)







nums = [0]
b = []
c= []
for i in range(len(nums)):
    if nums[i] % 2 == 0:
        b.append(nums[i])
    if nums[i] % 2 != 0:
        c.append(nums[i])
print(b,c)
b.extend(c)
print(b)



prices = [7,1,5,3,6,4]
a = prices.copy()
a.sort(reverse = True)
b = []
if a == prices :
    print(0)
if a != prices:
      for i in range(len(prices)):
            for j in range(len(prices)):
                  if i != j  and i > j:
                       a = prices[i]-prices[j]
                       if a > 0 :
                              print(a,prices[j])





accounts = accounts = [[2,8,7],[7,1,3],[1,9,5]]
ans = 0
for account in accounts:
    ans = max(ans,sum(account))
print(ans)


prices = [7,1,5,3,6,4]
a = prices.copy()
a.sort(reverse = True)
b = []
if a == prices :
        print(0)
if a != prices:
    ans = 0
    for i in range(len(prices)):
            for j in range(len(prices)):
                if i != j  and i > j:
                    a = prices[i]-prices[j]
                    if a > 0:
                        ans = max(ans,a)
    print(ans)
 





#spiral matrix
matrix=[[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16],[17,18,19,20],[21,22,23,24]]
n= len(matrix)
m=len(matrix[0])
colstart=0
colend=m-1
rowstart = 0
rowend = n-1
total = m*n
ans = []
c=0

while c<total:
     for i in range(colstart,colend+1):
          ans.append(matrix[rowstart][i])
          c += 1
     if c == total:
          break
     rowstart +=1
     for i in range(rowstart,rowend+1):
          ans.append(matrix[i][colend])
          c += 1
     if c == total:
          break
     colend -=1
     for i in range(colend,colstart-1,-1):
          ans.append(matrix[rowend][i])
          c += 1
     if c == total:
          break
     rowend -=1
     for i in range(rowend,rowstart-1,-1):
          ans.append(matrix[i][colstart])
          c += 1
     if c == total:
          break
     colstart +=1
print(ans)





list1 = [1,2,3,4,5,1,2,1,3,2,1,2,3,2,4,5]
freq = {}
for i in list1:
     if i not in freq:
          freq[i] = 1
     else:
          freq[i] += 1
print(freq)


s = "anargam"
t = "nagaram"
a = max(len(s),len(t))
s1 = list(s)
t1 = list(t)
count = 0
count1 = 0
for i in range(len(s1)):
             for j in range(len(t1)):
                 if s1[i] == t1[j] and s1.count(s1[i]) != t1.count(t1[j]):
                     count = count + 1
print(count)
for i in s:
    if i not in t:
                     count1 = count1 + 1
print(count1)
if count == 0 and count1 == 0:
            print(True)
else:
            print(False)
                     
## group anargam 49

s = "xyzzaz"
n = len(s)
b = []
count = 0
for i in range(n):
        for j in range(i, n):
            a = (s[i:j+1])
            b.append(a)   
print(b) 
set1 = set(b) 
c = []
d = []
for i in b:
     for j in i :
          if i.count(j) > 1:
               c.append(i)
print(list(set(c)))
d = []
result = 0
for i in b:
     if i not in c:
          print(len(i))
          d.append(len(i))
print(max(d))




# searching and sorting
# how to sort an list

'''tc - time complexity'''
'''bubble sort'''
n = [1,2,5,3,8,4,6,7]
l = len(n)
for i in range(l):
     isswap = False
     for j in range(l-i-1):
          if n[j] > n[j+1]:
               temp = n[j]
               n[j] = n[j+1]
               n[j+1] = temp
               isswap = True
     if not isswap:
          break 
print(n) 
# best tc - '''o(n)''',worst tc - '''o(n^2)'''
'''intersection sort'''
nums = [1,2,5,3,8,4,6,7]
n = len(nums)
for i in range (1,n):
     key = nums[i]
     j = i - 1
     while j >= 0 and nums[j] > key:
          nums[j+1] = nums[j]
          j = j-1
     nums[j+1] = key
print(nums) 
# best tc - '''o(n)''',worst tc - '''o(n^2)'''
'''selection sort'''
nums = [1,2,5,3,8,4,6,7]
n = len(nums)
for i in range(n):
     mn = nums[i]  
     ind = i
     for j in range(i+1,n):
          if nums[j]  < mn:
               mn = nums[j]
               ind = j
     temp = nums[i]
     nums[i] = nums[ind]
     nums[ind] = temp
print(nums) # best tc - '''o(n^2)''',worst tc - '''o(n^2)'''



# merge sort
def merge(arr, left, mid, right):
    n1 = mid - left + 1
    n2 = right - mid
    L = [0] * n1
    R = [0] * n2
    for i in range(n1):
        L[i] = arr[left + i]
    for j in range(n2):
        R[j] = arr[mid + 1 + j]     
    i = 0  
    j = 0  
    k = left  
    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1
def mergeSort(arr, left, right):
    if left < right:
        mid = (left + right) // 2

        mergeSort(arr, left, mid)
        mergeSort(arr, mid + 1, right)
        merge(arr, left, mid, right)
if __name__ == "__main__":
    arr = [38, 27, 43, 10]
   
    mergeSort(arr, 0, len(arr) - 1)
    for i in arr:
        print(i, end=" ")
    print()
 # best tc - '''o(nlog(n))''',worst tc - '''o(nlog(n))'''


# quick sort
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            swap(arr, i, j)
    swap(arr, i + 1, high)
    return i + 1
def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]
def quickSort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)
if __name__ == "__main__":
    arr = [10, 7, 8, 9, 1, 5]
    n = len(arr)
    quickSort(arr, 0, n - 1) 
    for val in arr:
        print(val, end=" ")
 # best tc - '''o(nlogn)''',worst tc - '''o(n^2)'''


'''counting sort'''
nums = [1,4,3,2,5,9,8,6,7]
n = len(nums)
mx = max(nums)

freq= [0]*(mx+1)
for i in nums:
     freq[i] += 1
nums = []
for i in range(0,mx+1):
     while freq[i]>0:
          nums.append(i)
          freq[i] -= 1
print(nums)
# best tc - '''o(mx)''',worst tc - '''o(mx)'''

'''bubble and intersection sort are adavtive adavtive means te sort which change its algorithm accorting to te position of the list'''
'''merge sort does not have a stable algorithm but the other sort have stable algorithm'''
'''bubble,intersection,selection and quick sort are in place'''


nums = [2,0,2,1,1,0]
a = nums.count(0)
b = nums.count(1)
c= nums.count(2)
d = "0"*a+"1"*b+"2"*c
e = list((d))
f = []   
for i in e:
     if int(i) in nums:
         nums.remove(int(i))
         nums.append(int(i)) 
print(nums)        



# linear search 
'''time complexity = o(n)'''
def search(nums, target) :
        if target in nums:
            return nums.index(target)
        else:
            return -1
nums = [1,3,5,6]  
target = 6
print(search(nums,target))



# binary search 
'''time complexity = o(logn)'''
nums = [1,3,5,6] 
target = 8
def search(nums,target):
    i = 0
    j = len(nums) - 1
    while i <= j:
        mid = (i+j)//2
        if target == nums[mid]:
            return (mid)
        elif target > nums[mid]:
            i = mid + 1
        else:
            j = mid-1
    return -1
print(search(nums,target))           
        

# read the 33 num 35 num and 34 num  875 , 74 also prosno from leetcode


nums = [5,7,7,8,10]
target = 8
if target in nums:
     a = nums.index(target)
     b = nums.count(target)
     c=nums.index(target,a+b-1,len(nums))
print(a,b,c)  




# binary search on matrix
def searchMatrix( matrix, target):
            cols = len(matrix[0])
            rows = len(matrix)
            l = 0
            r = cols*rows-1
            while l <= r:
                mid = (l+r)//2
                if matrix[mid//cols][mid%cols] == target: # mid//cols = row and mid%cols = col
                    return True
                elif  matrix[mid//cols][mid%cols] < target:
                    l = mid + 1
                else:
                    r = mid - 1
            return False
matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
target = 3  
print(searchMatrix(matrix,target))                   



# find peak element
def find_peak_binary(nums):
    left = 0
    right =len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[mid + 1]:
            right = mid
        else:
            left = mid + 1
    return nums[left]
print(find_peak_binary([1, 3, 2, 5, 4]))  # Output: 5



# find minimum in rotated sorted array
def findMin(nums):  
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]               
print(findMin([3,4,5,1,2]))  # Output: 1





# linked list
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
a = Node(1)
b = Node(2)
c = Node(3)
a.next = b
b.next = c  


'''traverse a linked list'''
head = a
curr = head 
sum = 0
def printedlinkedlist(curr):
    sum = 0
    while curr!= None:
        print(curr.data,end=" ")
        sum = sum + curr.data
        curr = curr.next 
    print("sum =", sum)
printedlinkedlist(curr)



'''insert at the beginning  of linked list'''
newnode = Node(0)
newnode.next = head 
head = newnode
printedlinkedlist(head) 



'''insert at the end of linked list'''
newnode1 = Node(4)
curr = head
while curr.next != None:
    curr = curr.next     
curr.next = newnode1   
printedlinkedlist(head) 
 


'''insert at given position of linked list'''
position = 2
newnode2 = Node(9)
curr = head
for i in range(position-1) :
    curr = curr.next
newnode2.next = curr.next
curr.next = newnode2
printedlinkedlist(head)



'''delete at the beginning of linked list'''
head = head.next
printedlinkedlist(head)



'''delete at the end of linked list'''
curr = head 
while curr.next.next!= None:
     curr = curr.next
curr.next = None
printedlinkedlist(head)



'''delete at given position of linked list'''
position =   2  
curr = head
for i in range(position-1): 
     curr = curr.next
curr.next = curr.next.next
print("head" ,"=",head.data)
printedlinkedlist(head)



#####  doubly linked list ####
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None
a = Node(1)
b = Node(2)     
c = Node(3)
a.next = b
b.prev = a
b.next = c
c.prev = b
head = a
printedlinkedlist(head)

# circular linked list
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None        
a = Node(1)
b = Node(2) 
c = Node(3)
a.next = b  
b.next = c
c.next = a
head = a
curr = head 
while True:
        print(curr.data,end=" ")
        curr = curr.next 
        if curr == head:
            break



class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)
e = Node(5)
f= Node(6)
a.next = b
b.next = c  
c.next = d
d.next = e
e.next = f
f.next = None

count = 0
head  = a
curr = head

while curr != None:
     count = count + 1
     curr = curr.next
for i in range(count//2):
     head = head.next
def printedlinkedlist(curr):
    a = []
    while curr!= None:
        a.append(curr.data)
        curr = curr.next 
    return a
printedlinkedlist(head)


'''first and slow pointer'''
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)
e = Node(5)
f= Node(6)
a.next = b
b.next = c  
c.next = d
d.next = e
e.next = f
f.next = None

slow_ptr = a
fast_ptr = a

while fast_ptr != None and fast_ptr.next != None:
    slow_ptr = slow_ptr.next
    fast_ptr = fast_ptr.next.next

print(slow_ptr.data)



# problem
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None    
a = Node(1)
b = Node(2)
#c = Node(3)
#d = Node(4)
#e = Node(5)
#f= Node(6)

a.next = b
b.next = None
head = a
curr = head
count = 0
curr = head
n = 2
while curr != None:
    count = count + 1
    curr = curr.next
position = count - n
print("position =",position)
curr = head
if position == 0:  # Delete head
    print(head.next) 
else:
    for i in range(position-1): 
        curr = curr.next
    print("curr =",curr.next.data)   
    curr.next = curr.next.next
    print("head" ,"=",head.data)


'''reverse a linked list'''
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)
e = Node(2)
f= Node(1)
a.next = b
b.next = c  
c.next = d
d.next = e
e.next = f
f.next = None
head = a
curr = head   
prev = None
nxt = None
a = []
while curr != None:
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt
head = prev
curr = head 
count = 0
sum = 0
while curr != None:
    print(curr.data)
    curr = curr.next
    count = count + 1
print("count =",count)
print(a)
l = 0
r = len(a) - 1
while l <= r:
    if a[l] == a[r]:
        l = l + 1
        r = r - 1
    else:
        print(False)
        break
print(True)


# last element of linked list
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)
e = Node(5)
f= Node(6)
a.next = b
b.next = c
c.next = d
d.next = e
e.next = f
f.next = None
head = a
curr = head
while curr.next != None:
    curr = curr.next
print(curr.data)






def addTwoNumbers(l1, l2):
    dummy = Node(0)
    curr = dummy
    carry = 0
    while l1 or l2 or carry:
        val1 = l1.data if l1 else 0
        val2 = l2.data if l2 else 0
        total = val1 + val2 + carry
        carry = total // 10
        curr.next = Node(total % 10)
        curr = curr.next
        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next
    return dummy.next