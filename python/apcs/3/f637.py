s=input()
n=int(input())
cnt=0
idx=0
def f(n):
    global idx, cnt
    c=s[idx]
    idx+=1
    if c=="1":
        cnt+=n*n
    elif c=="0":
        pass
    elif c=="2":
        for _ in range(4):
            f(n//2)
f(n)
print(cnt)