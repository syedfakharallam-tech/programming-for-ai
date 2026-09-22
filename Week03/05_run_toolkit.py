import student_toolkit
name=input("Enter student name: ")
marks_text=input("Enter comma separated marks: ")
try:
    marks=student_toolkit.parse_marks(marks_text)
except ValueError as error:
    print("Invalid marks: ",error)

print(marks)
summary=student_toolkit.generate_summary(name,marks)
print(f"===== SUMMARY ======\n{summary}")

student_toolkit.save_report("student_report.txt",summary)


