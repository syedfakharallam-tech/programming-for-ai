weight=float(input("Enter your age in kilograms: "))
height=float(input("Enter your height in meters: "))
bmi=(weight/height)**2

if bmi<18.5:
    print("Under weight")
elif bmi<25:
    print("NOrmal")
elif bmi<30:
    print("Over weight")
else:
    print("Obese")
