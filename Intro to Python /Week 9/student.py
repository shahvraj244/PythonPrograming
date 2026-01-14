class Student:
    def __init__(self, name, student_id, major):
        self.name = name
        self.student_id = student_id
        self.major = major

    def __str__(self):
        return f"Name: {self.name}, ID: {self.student_id}, Major: {self.major}"

class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major, year):
        # Corrected: remove 'self' from the super() call
        super().__init__(name, student_id, major)
        self.year = year

    def __str__(self):
        return super().__str__() + f", Year: {self.year}"

    def getName(self):
        return self.name

if __name__ == "__main__":
    student = Student("Jack", "U6658794", "Computer Science")
    print(student)

    undergrad = UndergraduateStudent("Nate", "R2343245", "Chemistry", "Freshman")
    print(undergrad)

    undergrad.getName()