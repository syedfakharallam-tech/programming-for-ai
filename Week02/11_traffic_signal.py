density=input("Select traffic densities:-\nLow\nMedium\nHigh\nEnter your choice: ").strip().lower()
emergency_vehicle_is_present=input("1.Emergency vehicle is present:- \nYes\nNo\nEnter your choice: ").strip().lower()
if emergency_vehicle_is_present=="no":
    if density=="low":
        print("green-light times of 20")
    elif density=="medium":
        print("green-light times of 40")
    elif density=="high":
        print("green-light times of 60")
    else:
        print("Unrecognized density")
elif emergency_vehicle_is_present=="yes":
    print("Emergency override.")
else:
    print("Invalid input")
    