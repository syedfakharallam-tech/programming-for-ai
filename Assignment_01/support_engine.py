def read_float(prompt,min,max):
    """Reads a float input from the user based on given boundaries"""
    while True:
        try:
            value=float(input(prompt))
        except:
            print("Enter numerical value.")
        else:
            if value>=min and value<=max:
                return value
            else:
                print(f"Enter the value between {min} and {max}.")

def read_int(prompt,min):
    """reads only integer value from the user"""
    while True:
        try:
            value=int(input(prompt))
        except :
            print("Enter numerical integer value.")
        else:
            if value>=min:
                return value
            else:
                print(f"Enter value greater than {min}.")        

def classify_support(attendance,assignment_average,missed_submissions):
    """it returns the category based on the attendance percentage, assignment average, missed submission"""
    if attendance<60 or missed_submissions>=4:
        return "High priority"
    elif attendance<75 or assignment_average<60 or missed_submissions>=2:
        return "Moderate priority"
    else:
        return "Routine monitoring"

def formate_message(category):
    """Returns the advisory message based on the given category."""
    if category=="High priority":
        return "Immediate academic support is required."
    elif category=="Moderate priority":
        return "Monitor progress and provide targeted guidance."
    else:
        return "Continue routine monitoring."

def main():
    attendance=read_float("Attendance percentage: ",0,100)
    assignment_average=read_float("Assignment average: ",0,100)
    missed_submission=read_int("Missed submissions: ",0)

    category=classify_support(attendance,assignment_average,missed_submission)
    advisory_message=formate_message(category)

    print(f"\nSupport category: {category}\nAdvisory: {advisory_message}")

if __name__=="__main__":
    main()
