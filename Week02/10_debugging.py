for i in range(5):
    print(i) 
#the error: missing :
#it occurred because : is missing at line 1 after range(5)


x = 5 
if x == 5: 
    print(x) 
#the error: used assignment operator = 
##instead of comparison operator == in condition on line 8


x = 0 
while x < 10: 
    print(x) 
    x+=1
#there is logical error in loop:"it will run infinitely" 
#adding x+=1/increment for x will stop the after some iterations
