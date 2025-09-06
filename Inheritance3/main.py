class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
        
    def print_name(self):
        print("First name is", self.fname, "Last name is", self.lname)
    
class Student(Person):
    def __init__(self, fname, lname, age):
        super().__init__(fname, lname)
        self.age = age
    def print_name(self):
        print("First name is", self.fname, "Last name is", self.lname, "Age is", self.age)
        
        
s1 = Student("Tom","cruse","25")
s1.print_name()
p1 = Person("Arun", "Kumar")
p1.print_name()
        