class Course:
    def __init__(self, course_name):
        self.__course_name = course_name
        self.__students = []

    def add_student(self, student):  
        if student not in self.__students:
            self.__students.append(student)
        else:
            print(f"{student} is already enrolled in {self.__course_name}.")

    def get_course_name(self):  
        return self.__course_name

    def get_students(self):  
        return self.__students

    def get_number_of_students(self):  
        return len(self.__students)

    def drop_student(self, student):  
        if student in self.__students:
            self.__students.remove(student)
            print(f"{student} has been dropped from {self.__course_name}.")
        else:
            print(f"{student} is not enrolled in {self.__course_name}.")

    def __str__(self):
        return f"Course Name: {self.__course_name}, Enrolled Students: {', '.join(self.__students)}"
    
class InPersonCourse(Course):
    def __init__(self, course_name, room_number, schedule, max_seats):
        super().__init__(course_name)
        self.__room_number = room_number
        self.__schedule = schedule
        self.__max_seats = max_seats
    
    def add_student(self, student):
        if self.get_number_of_students() < self.__max_seats:
            super().add_student(student)
        else:
            print(f"Cannot enroll {student}, class is full.")
    
    def __str__(self):
        base_str = super().__str__()
        return (f"{base_str}, Room: {self.__room_number}, Schedule: {self.__schedule}, Max Seats: {self.__max_seats}")

if __name__ == "__main__":
    course = InPersonCourse("MAC2312", "Room 2014", "MWF 11am - 11:50am", 30)
    print(course)
    course.add_student("Alice")
    course.add_student("Bob")
    course.add_student("Jake")
    print(course)

