from student_utils import calculate_avg,calculate_grade

def parse_marks(text):
    """Convert comma separated text into marks"""
    if not text.strip():
        raise ValueError("Enter at least one mark.")

    parts=text.split(",")
    marks=[]
    
    for part in parts:
        if not part.strip():
            raise ValueError("A marks is missing between commas.")
        mark=float(part.strip())

        if mark<0 or mark>100:
            raise ValueError("Every mark must be between 0 to 100.")
        marks.append(mark)

    return marks

def generate_summary(name, marks):
    avg=calculate_avg(marks)
    return f"Name: {name}\nMarks: {marks}\nAverage: {avg:.2f}\nGrade: {calculate_grade(avg)}"

def save_report(filename,report):
    """write a report to UTF-8 text file"""
    with open(filename,"w",encoding="utf-8") as file:
        file.write(report)

