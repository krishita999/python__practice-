for i in range (0,5,+1):
    for j in range(0,i,+1):
        print(" ",end=" ")
    for k in range(5,i,-1):
        print("*",end=" ")
    for l in range(i,4,+1):
        print("*",end=" ")
    print()

for i in range(0,5,+1):
    for j in range(5,i+1,-1):
        print(" ",end=" ")
    for k in range(0,i+1,+1):
        print("*",end=" ")
    for l in range(0,i,+1):
        print("*",end=" ")
    print()
print()


for i in range(0,5,+1):
    print(" * ",end="")
print()
for i in range(0,3):
    for j in range(0,1):
        print(" * ",end="")
    for j in range(0,3,+1):
        print("   ",end="")
    for k in range(0,1):
        print(" * ",end="")
    print()
for i in range(0,5,+1):
    print(" * ",end="")

s='python'
print(s[::2])
i='banana'
print(i.replace('a','A'))



