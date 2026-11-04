class Student:
    def __init__(self,sap_id,name,marks):
        self.sap_id=sap_id
        self.name=name
        self.set_marks(marks)


    def set_marks(self,marks):
        if not marks:
            raise ValueError("Marks cannot be empty")
        for mark in marks:
            if mark<=0 or mark>=100: pass


    def calculate_average(self):
        return sum(self._marks)/len(self._marks)

    def calculate_grades(average):
        if average>=85:
            return "A"
        elif average>=70:
            return "B"
        elif average>=60:
            return "C"
        elif average>=50:
            return "D"
        else:
            return "F"