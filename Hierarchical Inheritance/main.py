class Father:
    def __init__(self, father_name):
        self.father_name = father_name
    def print_info(self):
        print("Father's name is:", self.father_name)
        
class Son(Father):
    def __init__(self, father_name, son_name):
        super().__init__(father_name)
        self.son_name = son_name
    def print_info(self):
        print("Son name is:", self.son_name,
              "\nFather's name is:", self.father_name)
        
class Daughter(Father):
    def __init__(self, father_name, daughter_name):
        super().__init__(father_name)
        self.daughter_name = daughter_name
    def print_info(self):
        print("Daughter name is:", self.daughter_name,
              "\nFather's name is:", self.father_name)
f = Father("Mohammed")
s = Son("Mohammed", "Ali")
d = Daughter("Mohammed", "Noor")

f.print_info()
s.print_info()
d.print_info()
