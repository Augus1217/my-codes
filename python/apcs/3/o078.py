k=input()
l=int(input())
s=input()
dl=[]
cr=""
def cc(cr):
    if len(cr)==l:
        dl.append(cr)
        cr=""
    else:
        for i in k:
            cc(cr+i)
cc(cr)
st=set()
for i in range(len(s)-l+1):
    st.add(s[i:i+l])
for i in dl:
    if i not in st:
        print(i)
        break