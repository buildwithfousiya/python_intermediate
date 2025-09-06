class Grandfather:
    def __init__(self, grandfather_name):
        self.grandfather_name = grandfather_name
    def print_info(self):
        print("Grandfather's name is: ",self.grandfather_name)
    
class Father(Grandfather):
    def __init__(self, grandfather_name, father_name):
        super().__init__(grandfather_name)
        self.father_name = father_name
    def print_info(self):
        print("Father's name is: ",self.father_name,"Grandfather's name is: ",self.grandfather_name)
        
class Child(Father):
    def __init__(self, child_name, grandfather_name, father_name):
        super().__init__(grandfather_name, father_name)
        self.child_name = child_name
    def print_info(self):
        print("Child name is: ",self.child_name,"\nGrandfather's name is: ",self.grandfather_name,"\nFather's name is: ",self.father_name)
        
c1 = Child("Noor", "Ali", "Mohammed")
f1 = Father("Ali", "Mohammed")
gf1 = Grandfather("Mohammed")

c1.print_info()
f1.print_info()
gf1.print_info()