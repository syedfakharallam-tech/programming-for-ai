marks = [78, 65, 92, 85, 48, 91]
passing_marks=[mark for mark in marks if mark>=50]
failing_marks=[mark for mark in marks if mark<50]
total=0
highest=marks[0]
lowest=marks[0]
for mark in marks:
    total+=mark
    if mark>highest:
        highest=mark
    if mark<lowest:
        lowest=mark
average=total/len(marks)

print(f"Passing {passing_marks}")
print(f"Failing {failing_marks}")
print(f"Average {average}")
print(f"Lowest {lowest}")
print(f"Highest {highest}")