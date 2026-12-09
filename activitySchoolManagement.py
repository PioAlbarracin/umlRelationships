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

class GuidanceCounselor(Person):

    def __init__(self, name, age):
        super().__init__(name, age)

    def role(self):
        return f'{self.name} is a guidance counselor'

    def assist_student(self):
        return f'{self.name} is assisting students'

student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)
guidancecounselor1 = GuidanceCounselor("Mr. Guy Dans C. Ounsel Ore", 45)

#It is better because it encapsulates the attribute age, and is only accessed via the getter method. Which is detected by the computer and is then printed without issue.

people = [student1, teacher1, principal1, guidancecounselor1] # Including the guidance counselor, even if it is not required.

for person in people:
    print(person.get_info())
    print(f'Age: {person.age}')

    if isinstance(person, Student):
        print(person.study())
    elif isinstance(person, Teacher):
        print(person.teach())
    elif isinstance(person, Principal):
        print(person.manage_school())
    elif isinstance(person, GuidanceCounselor):
        print(person.assist_student())

    print(person.role()) # calls the role method for all
    print()  # Blank line between people