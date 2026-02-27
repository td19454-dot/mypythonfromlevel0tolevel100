'''knapsnack  problem'''
#bounded map
def knapsnack(i,values,weight,w,n):
    if i == n:
        return 0
    take = 0
    if weight[i]<= w:
        take = values[i] + knapsnack(i+1,values,weight,w-weight[i],n)
    nottake =  knapsnack(i+1,values,weight,w,n)
    return(max(take,nottake))
n = 5
values = [10,5,8,5,3]
weight =  [3,2,4,6,4]
w = 6
print(knapsnack(0,values,weight,w,n))

# unbounded map
def knapsnack(i,values,weight,w,n):
    if i == n:
        return 0
    take = 0
    if weight[i]<= w:
        take = values[i] + knapsnack(i,values,weight,w-weight[i],n)
    nottake =  knapsnack(i+1,values,weight,w,n)
    return(max(take,nottake))
n = 5
values = [10,5,8,5,3]
weight =  [3,2,4,6,4]
w = 6
print(knapsnack(0,values,weight,w,n))
