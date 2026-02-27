class stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("pop from empty stack")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("peek from empty stack")

    def size(self):
        return len(self.items)
stack = stack()
stack.push(1)
stack.push(2)   
stack.push(4)
stack.push(5)
print(stack.peek())  # Output: 5
print(stack.pop())  # Output: 5
print(stack.peek()) # Output: 4
print(stack.size()) # Output: 3
print(stack.is_empty()) # Output: False


#linked list using stack
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class stack_linked_list:
    def __init__(self):
        self.top = None
        self.size_count = 0

    def is_empty(self):
        return self.top is None

    def push(self, data):
        self.size_count += 1
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        self.size_count -= 1
        if self.is_empty():
            raise IndexError("pop from empty stack")
        popped_node = self.top
        self.top = self.top.next
        return popped_node.data

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.top.data

    def size(self):
        return self.size_count
stack = stack_linked_list()
stack.push(10)  
stack.push(20)
stack.push(30)
stack.push(40)
print(stack.pop())  # Output: 40
print(stack.peek()) # Output: 30
print(stack.size()) # Output: 3



'''queue using array'''
class queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        raise IndexError("dequeue from empty queue")

    def popleft(self):
        return self.dequeue()

    def front(self):
        if not self.is_empty():
            return self.items[0]
        raise IndexError("front from empty queue")

    def rear(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("rear from empty queue")

    def size(self):
        return len(self.items)

queue = queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(queue.size()) 
print(queue.dequeue())  # Output: 1
print(queue.front())   # Output: 2
print(queue.rear())    # Output: 3
print(queue.size())    # Output: 2


# queue using linked list
class Node: 
    def __init__(self, data):
        self.data = data
        self.next = None
class queue_linked_list:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size_count = 1

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        new_node = Node(data)
        if self.front is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node
        self.size_count += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        temp = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.size_count -= 1
        return temp.data

    def size(self):
        return self.size_count
queue = queue_linked_list()
queue.enqueue(10)   
queue.enqueue(20)
queue.enqueue(30)   
print(queue.dequeue())  # Output: 10
print(queue.size())    # Output: 2      



""''''double ended queue using linked list'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class deque_linked_list:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size_count = 0 
    def is_empty(self):
        return self.front is None
    def add_front(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            new_node.next = self.front
            self.front = new_node
        self.size_count += 1
    def add_rear(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.size_count += 1
    def remove_front(self):
        if self.is_empty():
            raise IndexError("remove from empty deque")
        temp = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.size_count -= 1
        return temp.data
    def remove_rear(self):
        if self.is_empty():
            raise IndexError("remove from empty deque")
        if self.front == self.rear:
            temp = self.rear
            self.front = self.rear = None
            self.size_count -= 1
            return temp.data
        curr = self.front
        while curr.next != self.rear:
            curr = curr.next
        temp = self.rear
        self.rear = curr
        self.rear.next = None
        self.size_count -= 1
        return temp.data
    def size(self):
        return self.size_count
    
deque = deque_linked_list()
deque.add_rear(1)       
deque.add_rear(2)
deque.add_front(0)  
print(deque.remove_front())  # Output: 0
print(deque.remove_rear())   # Output: 2    
print(deque.size())          # Output: 1
'''232 problems from leetcode plis see the from leetcode'''

