# A class representing a study course where students can be added
class StudyCourse:
    def __init__(self, course_name):
        self.course_name = course_name
        self.__students = set()  # Using a set to store students for uniqueness

    def add_student(self, student_name):
        self.__students.add(student_name)

    def is_student_enrolled(self, student_name) -> bool:
        return student_name in self.__students

    def remove_student(self, student_name):
        if student_name in self.__students:
            self.__students.remove(student_name)
            # send an email to the student
            # notify SCS 
            # ...
        else:
            print(f"Student {student_name} is not enrolled in the course.")
    
    def __str__(self):
        return f"Course: {self.course_name}, Students: {', '.join(self.__students)}"


if __name__ == "__main__":
    # Example usage of the StudyCourse class
    course = StudyCourse("Introduction to Python")
    course.add_student("Alice")
    course.add_student("Bob")
    course.add_student("Charlie")

    print(course)  # Output: Course: Introduction to Python, Students: Alice, Bob
    print(course.is_student_enrolled("Alice"))  # Output: True
    print(course.is_student_enrolled("Charlie"))  # Output: False
    print(course.is_student_enrolled("Charlie"))  # Output: False
  
    # unsolicited fiddling with the students list (not recommended)
    #course.__students.remove("Bob")
    course.remove_student("Bob")  # Proper way to remove a student
    print(course)  # Output: Course: Introduction to Python, Students: Alice, Charlie