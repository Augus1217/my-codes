m,n=map(int,input().split())
l=[int(x) for x in input().split()]
cnt=0
win={}
for i in range(m):
    x=l[i]
    win[x]=win.get(x,0)+1
if len(win)==m:
    cnt+=1
for i in range(m,n):
    a=l[i]
    win[a]=win.get(a,0)+1
    d=l[i-m]
    win[d]-=1
    if win[d] == 0:
        del win[d]
    if len(win)==m:
        cnt+=1
print(cnt)