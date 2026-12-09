# Students and Employees are derived from a common base class Person
# The Person class has a name and an email address, and can send an email to another person.
# Students also have a matriculation id
# Employees also have an employee id and a department

class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def send_email(self, recipient, subject, message):
        # Simulate sending an email
        print(f"Sending email to {recipient.email} with subject '{subject}' and message '{message}'")

class Student(Person):
    def __init__(self, name, email, matriculation_id):
        super().__init__(name, email)
        self.matriculation_id = matriculation_id

    def send_email(self, recipient, subject, message):
        # Simulate sending an email from a student
        print(f"Student {self.name} is sending email to {recipient.email} with subject '{subject}' and message '{message}'")

class Employee(Person):
    def __init__(self, name, email, employee_id, department):
        super().__init__(name, email)
        self.employee_id = employee_id
        self.department = department

if __name__ == "__main__":
    # Example usage of the Person, Student, and Employee classes
    student = Student("Alice", "alice@example", "S12345")
    employee = Employee("Bob", "bob@example", "E54321", "Engineering & Management")

    print(student.email)
    print(employee.email)

    student.send_email(employee, "Hello", "This is a test email from Alice to Bob.")
    employee.send_email(student, "Re: Hello", "This is a reply from Bob to Alice.")