from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_info(self):
        return f"Name: {self.name}"

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative.")
        self.__age = value

    @abstractmethod
    def role(self):
        pass

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self):
        return f"{self.name} is studying."

    def role(self):
        return f'{self.name} is a student'

class Teacher(Person):

    def __init__(self, name, age):
        super().__init__(name, age)

    def teach(self):
        return f"{self.name} is teaching."

    def role(self):
        return f'{self.name} is a teacher'

class Principal(Person):

    def __init__(self, name, age):
        super().__init__(name, age)

    def role(self):
        return f'{self.name} is the principal'

    def manage_school(self):
        return f'{self.name} is managing the school'


student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)

#It is better because it encapsulates the attribute age, and is only accessed via the getter method. Which is detected by the computer and is then printed without issue.

print(student1.get_info()) # For the student class
print(f'Age: {student1.age}')
print(student1.study())
print(student1.role())
print("\n")

print(teacher1.get_info()) # For the teacher class
print(f'Age: {teacher1.age}')
print(teacher1.teach())
print(student1.role())
print('\n')

print(principal1.get_info())
print(f'Age: {principal1.age}')
print(principal1.manage_school())
print(principal1.role())
print('\n')
