try:
    age=int(input("Enter your age: "))
except ValueError:
    print("Please enter the valid input!")


try:
    num1=float(input("Enter number one: "))
    num2=float(input("Enter number two: "))
    result=num1/num2

except ValueError:
    print("Please enter the valid input")

except ZeroDivisionError:
    print("Denominator cannot be zero!")
else:
    print(f"Result: {result}")    


