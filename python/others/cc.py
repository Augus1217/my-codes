w,h=map(int,input("w h:").split())
x,y=map(int,input("x y:").split())
m=int(input("m:"))
xyl=[]
for i in range(m):
    xyl.append([int(x) for x in input("x y:").split()])
cmd=input("cmd:")
rec=[[x,y]]
t=[]
bl=sm=0
for i in range(len(cmd)):
    if cmd[i]=="U":
        y+=1
        if [x,y] in xyl or y>h:
            y-=1
            bl+=1
        else:
            t=[x,y]
    elif cmd[i]=="D":
        y-=1
        if [x,y] in xyl or y<0:
            y+=1
            bl+=1
        else:
            t=[x,y]
    elif cmd[i]=="L":
        x-=1
        if [x,y] in xyl or x<0:
            x+=1
            bl+=1
        else:
            t=[x,y]
    elif cmd[i]=="R":
        x+=1
        if [x,y] in xyl or x>w:
            x-=1
            bl+=1
        else:
            t=[x,y]
    if t in rec:
        sm+=1
    else:
        rec.append(t)
print(x,y,bl,sm)