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



