def calculate_grade(marks):
    """
    Returns grades based on the given marks

    Args:
        marks: Numeric marks out of 100.
    
    Returns:
        Grade A,B,C,D,F based on the marks given.
    """
    if marks >= 85:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

def calculate_avg(marks):
    """
    Return the average mean of numeric list

    args:
        marks: a list of marks
    returns:
        float: average of the total marks
    """
    return sum(marks)/len(marks)

def format_summary(name,average,grade):
    return f"Name: {name}\nAverage: {average:.2f}\nGrade: {grade}"
