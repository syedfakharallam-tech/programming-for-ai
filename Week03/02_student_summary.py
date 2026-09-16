import student_utils

name="Fakhar"
marks=[78,86,91]
average=student_utils.calculate_avg(marks)
grade=student_utils.calculate_grade(average)
summary=student_utils.format_summary(name,average,grade)

print(summary)