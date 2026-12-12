from person import Person

class Student(Person):
    def __init__(self, name, address, age, student_id):
        super().__init__(name, address, age)
        self.student_id = student_id
    
    def greet(self):
        print("Greetings from the student " + self.get_name())

student1 = Student("Alice", "123 Main St", 20, "S12345")
student1.greet()