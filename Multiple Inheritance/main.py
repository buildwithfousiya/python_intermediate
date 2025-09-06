class Father:
    def __init__(self, name, address):
        self.father_name = name
        self.father_address = address
    def print_info(self):
        print("Name is", self.father_name, "Address is", self.father_address)
        
class Mother:
    def __init__(self, name):
        self.mother_name = name
    def print_info(self):
        print("Name is", self.mother_name)
        
class Child(Father, Mother):
    def __init__(self,name, age, father_name, father_address, mother_name):
        Father.__init__(self, father_name, father_address)
        Mother.__init__(self, mother_name)
        self.name = name
        self.age = age
    def print_info(self):
        print("Child name is", self.name,
        "\nChild age is ", self.age, 
        "\nAddress is", self.father_address, 
        "\nFather's name is", self.father_name, 
        "\nMother's name is", self.mother_name)

f = Father("Mohammed", "asdfg")
m = Mother("Fathima")
c = Child("Ali", 14, "Mohammed", "asdfg", "Fathima")
f.print_info()
m.print_info()
c.print_info()
