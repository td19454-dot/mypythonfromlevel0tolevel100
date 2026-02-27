# theory
'''a graph data structure is a collection of nodes (or vertices) connected by edges. Graphs can be directed or undirected, weighted or unweighted, and can represent various real-world systems such as social networks, transportation networks, and communication networks.'''
'''adjacency list representation of graph'''
'''adjacency is more space efficient for sparse graphs, while adjacency matrix allows for faster edge lookups in dense graphs.'''
'''path is a sequence of edges that connects a sequence of vertices in a graph.'''
'''degree of a node is the number of edges connected to it. In directed graphs, we distinguish between in-degree (incoming edges) and out-degree (outgoing edges).'''


# problem application
'''adjancency list '''
n = 6 # number of nodes
e = 7 # number of edges
adjstlist = []
for i in range(n):
    adjstlist.append([])        
edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]
for eddge in edges:
    x = eddge[0]
    y = eddge[1]
    adjstlist[x].append(y)
    adjstlist[y].append(x)  # for undirected graph    
for i in range(n):
    print(i, "is connected to", adjstlist[i])

'''adjacency matrix'''
n = 6 # number of nodes
e = 7 # number of edges
adjstmatrix = []
for i in range(n):
    adjstmatrix.append([0]*n)
edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]
for edge in edges:
    x = edge[0]
    y = edge[1]
    adjstmatrix[x][y] = 1
    adjstmatrix[y][x] = 1
for i in range(n):
    print(adjstmatrix[i])


numss= [0,1,3,0]
numss.index(0)  # returns 0
numss.index(0,1) # returns 3

'''bfs breadth first search'''
from collections import deque
n = 6
queue = deque()
visited = [False]*n
ans = []    
queue.append(0)
visited[0] = True
ans.append(0)
while len(queue)>0:
    front = queue.popleft()
    for x in adjstlist[front]:
        if visited[x]==False:
            queue.append(x)
            visited[x] = True
            ans.append(x)
print("bfs traversal is", ans)


'''dfs depth first search'''
n = 6
stack = []
visited = [False]*n
ans = []
stack.append(0)
visited[0] = True
ans.append(0)
while len(stack)>0:
    top = stack.pop()
    for x in adjstlist[top]:
        if visited[x]==False:
            stack.append(x)
            visited[x] = True
            ans.append(x)
print("dfs traversal is", ans)


'''dfs using recursion'''
n = 6
ans = []
visited = [False]*n
def dfs_recursive(i,adjstlist, visited):
    visited[i] = True
    ans.append(i)
    for x in adjstlist[i]:
        if  visited[x]==False:
            dfs_recursive(x, adjstlist, visited)
dfs_recursive(0, adjstlist, visited)
print("dfs recursive traversal is", ans)


'''detect cycle in undirected graph using bfs'''
visited = [False]*n
def bfscycle(i,parent, adjstlist, visited):
    visited[i] = True
    for x in adjstlist[i]:
        if x == parent:
            continue
        if visited[x]==True:
            return True
        if bfscycle(x, i, adjstlist, visited)==True:
            return True
    return False
print("cycle detected in undirected graph using bfs:", bfscycle(0, -1, adjstlist, visited))
print(adjstlist)



n = 5
edges = [(0, 1), (1, 2), (2, 3), (3, 1), (3, 4)]
adjstlist11 =[[1,3],[0,2],[1],[0],[0],[0,4]]
visited = [False]*n
def dfcycle(i,parent,adjstlist1,visited):
    visited[i] = True
    for x in adjstlist1[i]:
        if x== parent:
            continue
        if visited[x]==True:
            return True
        if dfcycle(x, i, adjstlist1, visited)==True:
            return True
    return False
print("cycle detected in undirected graph using dfs:", dfcycle(0, -1, adjstlist11, visited))



'''547 number of leetcode connected components in undirected graph'''


'''dijkstra's algorithm for shortest path in weighted graph'''
'''it have a source node from which we have to find shortest path to all other nodes in the graph'''
import heapq
n = 8   # number of nodes
edges = [(0, 1, 4), (0, 2, 4), (1, 2, 2), (2, 3, 3), (2, 4, 1), (2, 5, 6), (3,5,2), (4,5,3)]  # (u,v,w) u->v with weight w
adjstlist = [] 
for i in range(n):
    adjstlist.append([])    
for edge in edges:
    u = edge[0]
    v = edge[1]
    w = edge[2]
    adjstlist[u].append((v,w))
    adjstlist[v].append((u,w))
print("adjacency list with weights:", adjstlist)
dist = [float("inf")]*n
heap = []
dist[0]=0
heapq.heappush(heap, (0,0))  # (distance, node)
while len(heap)>0:
    d,u = heapq.heappop(heap)
    for v,w in adjstlist[u]:
            if dist[u]+w < dist[v]:
                dist[v] = dist[u]+w
                heapq.heappush(heap, (dist[v], v))  
print("shortest distance from source node 0 to all other nodes is:", dist)

''''bellman ford algorithm for shortest path in weighted graph with negative weights'''
weights_edges = [(0, 1, 4), (0, 2, -4), (1, 2, -2), (2, 3, 3), (2, 4, -1), (2, 5, 6), (3,5,-2), (4,5,3)]  # (u,v,w) u->v with weight w
n = 6
dist = [float("inf")]*n
dist[0] = 0
for i in range(n-1):
    for edge in weights_edges:
        u = edge[0]
        v = edge[1]
        w = edge[2]
        if dist[u]!=float("inf") and dist[u]+w < dist[v]:
            dist[v] = dist[u]+w
print("shortest distance from source node 0 to all other nodes using bellman ford is:", dist)


'''743 from leetcode network delay time using dijkstra's algorithm'''


'''prim's algorithm for minimum spanning tree'''
g = [[0,9,75,0,0],
     [9,0,95,19,42],
     [75,95,0,51,66],
     [0,19,51,0,31],
     [0,42,66,31,0]]
n = 5
visited = [False]*n
visited[0] = True
ans = 0
for _ in range(n-1):
    x = -1
    y = -1  
    minweight = float("inf")
    for i in range(n):
        for j in range(n):
            if g[i][j] != 0 and visited[i] == True and visited[j] == False:
                if g[i][j] < minweight:
                    minweight = g[i][j]
                    x = i
                    y = j
    visited[y] = True
    print("edge selected is", x, "-", y, "with weight", minweight)
    ans = ans + minweight
print("total weight of minimum spanning tree using prim's algorithm is", ans)



'''kruskal's algorithm for minimum spanning tree'''
'''topological sort for directed acyclic graph (DAG)'''
'''topological sort is a linear ordering of vertices such that for every directed edge u -> v, vertex u comes before v in the ordering.'''
'''it can not not be applied to graphs with cycles.'''


