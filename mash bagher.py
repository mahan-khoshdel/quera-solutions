s=input()
ms=s.strip().split(" ")
a=int(ms[0])
b=int(ms[1])
c=int(ms[2])
if a!=0 and b!=0 and c!=0 and (a+b+c)==180:
    print("Yes")
else:
    print("No")