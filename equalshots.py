a , b = map(int, input().split())

l_1 = []
for i in range(a):
    v, c = map(int, input().split())
    l_1.append((v, c))
 
l_2=[]
for i in range(b):
    v, c = map(int, input().split())
    l_2.append((v, c))
c1=0

for i in range(a):
    c1+=l_1[i][0]*l_1[i][1]
    
c2=0

for i in range(b):
    c2+=l_2[i][0]*l_2[i][1]
    
if c1==c2:
    print("Same")
else:
    print("Different")
