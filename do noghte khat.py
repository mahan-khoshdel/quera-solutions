s=input()
ms=s.strip().split(" ")
x1=int(ms[0])
x2=int(ms[1])
y1=int(ms[2])
y2=int(ms[3])
if x1==y1:
    print("Vertical")
if x2==y2:
    print("Horizontal")
else:
    print("Try again")