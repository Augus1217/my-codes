n,m,k=map(int, input().split())
q=[]
for i in range(n):
    q.append([int(x) for x in input().split()])
s=[]
for i in range(k):
    s.append([int(x) for x in input().split()])
minc=99999
for i in range(k):
    for j in range(n):
        