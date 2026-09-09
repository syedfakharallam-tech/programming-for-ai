number=int(input("ENter number: "))
for i in range(number):
    for j in range(i+1):
        print("*",end="")
    print("")
print()

for i in range(number,0,-1):
    for j in range(i):
        print("*",end="")
    print()

