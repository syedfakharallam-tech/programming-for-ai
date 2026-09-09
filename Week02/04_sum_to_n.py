n=int(input("Enter positive integer of n: "))
if n>=0:
    total=0
    for i in range(1,n+1):
        total+=i
    print(total)
else:
    print("You entered negative")