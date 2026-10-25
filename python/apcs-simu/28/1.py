n,m=map(int, input().split())
sp=[int(x) for x in input().split()]
s=input()
aft=""
for i in range(m):
    for j in range(sp[i]):
        aft+=s[j::sp[i]]
    s=aft
print(aft)