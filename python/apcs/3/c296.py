n,m,k=map(int,input().split())
a=list(range(1,n+1))
st=0
for i in range(k):
    st=(st+m-1)%len(a)
    a.remove(a[st])
print(a[st%len(a)])