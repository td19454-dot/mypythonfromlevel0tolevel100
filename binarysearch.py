'''binary tree''' 
# there is no  cycle in binary tree
# each node has at most two children
# left child < parent < right child
# edges = nodes-1
class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
head = Node(10)
head.left = Node(5)
head.right = Node(15)
head.left.right = Node(7)
head.left.left = Node(3)
head.right.right = Node(20)
head.right.left = None
print(head.left.right.data)  # Output: 7
print(head.right.data)       # Output: 15   
print(head.left.left.data)   # Output: 3

'''full binary tree means each node has either 0 or 2 children'''
'''perfect binary tree means all internal nodes have 2 children and all leaves are at same level'''
'''complete binary tree means all levels are completely filled except possibly the last level, which is filled from left to right'''
'''degenerate binary tree means each parent node has only one child'''
'''skewed binary tree means all nodes have only one child, either left or right'''
'''balanced binary tree means the height of the two subtrees of any node never differ by more than one'''
#preorder traversal 
a = []
def preorder_traversal(node):
    if node:
        print(node.data, end=' ')
        a.append(node.data)
        preorder_traversal(node.left)
        preorder_traversal(node.right)
        
preorder_traversal(head)
print(a)  # Output: [10, 5, 3, 7,15, 20]
#inorder traversal
def inorder_traversal(node):
    if node:
        inorder_traversal(node.left)
        print(node.data, end=' ')
        inorder_traversal(node.right)
inorder_traversal(head)  # Output: 3 5 7 10 15 20
print()
#postorder traversal
def postorder_traversal(node):
    if node:
        postorder_traversal(node.left)
        postorder_traversal(node.right)
        print(node.data, end=' ')
postorder_traversal(head)  # Output: 3 7 5 20 15 10
print()

# level order traversal
from collections import deque
from logging import root   
def level_order_traversal(root):
    if not root:
        return
    queue = deque([root])
    while queue:
        node = queue.popleft()
        print(node.data, end=' ')
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
level_order_traversal(head)  # Output: 10 5 15 3 7 20
print()


'''depth of binary tree'''
def depth_of_tree(node):
    if not node:
        return 0
    left_depth = depth_of_tree(node.left)
    right_depth = depth_of_tree(node.right)
    return max(left_depth, right_depth) + 1
print("Depth of the binary tree:", depth_of_tree(head))

'''height of binary tree'''
def height_of_tree(node):
    if not node:
        return 0
    left_height = height_of_tree(node.left)
    right_height = height_of_tree(node.right)
    return max(left_height, right_height) + 1
print("Height of the binary tree:", height_of_tree(head))



'''binary search tree has the property that for each node, all elements in its left subtree are less than the node's value'''
''''and all elements in its right subtree are greater than the node's value. This property allows for efficient searching, insertion, and deletion operations.'''
# structure of BST node
'''bst means binary search tree'''
'''read 700 problem from leetcode'''
class BSTNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
def searchBST( root, target):
    if root is None:
        return None
    curr = root
    while curr != None:
            if curr.val == target:
                return curr.val
            elif curr.val < target:
                    curr = curr.right
            else:
                    curr = curr.left
            return None

'''delete node in BST 450 leetcode  problem''' 
# avl tree is a self balancing binary search tree
'''it maintains the property that for any node in the tree, the heights of the left and right subtrees differ by at most one. This balance is achieved through rotations during insertion and deletion operations, ensuring that the tree remains approximately balanced.'''
'''it has a special factor called balance factor which have a value of -1,0,1'''
'''if balance factor >1 or <-1 then we need to perform rotations to balance the tree''' 
'''avl tree got it name from its inventors Adelson-Velsky and Landis'''
'''red black tree is another type of self balancing binary search tree'''
'''in red black tree each node has an extra bit for denoting the color of the node, either red or black'''
'''heap is a special tree based data structure which satisfies the heap property'''
'''in a max heap, for any given node C, if P is a parent node of C, then the key (the value) of P is greater than or equal to the key of C. In a min heap, the key of P is less than or equal to the key of C.'''
'''heaps are commonly implemented as binary heaps, which are complete binary trees that satisfy the heap property.'''
'''max heap and min heap are two types of heaps'''
'''max heap is a complete binary tree where the value of each node is greater than or equal to the values of its children'''
'''min heap is a complete binary tree where the value of each node is less than or equal to the values of its children'''
import heapq
max_heap = []
heapq.heappush(max_heap, -10)  # Push negative values to simulate max heap
heapq.heappush(max_heap, -5)    
heapq.heappush(max_heap, -20)
print(-heapq.heappop(max_heap))  # Output: 20   
min_heap = []
heapq.heappush(min_heap, 10)
heapq.heappush(min_heap, 5)
heapq.heappush(min_heap, 20)
print(heapq.heappop(min_heap))  # Output: 5
print(heapq.nlargest(2, min_heap))  # Output: [20, 10]
print(heapq.nsmallest(2, min_heap))  # Output: [5, 10]