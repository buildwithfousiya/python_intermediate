class A:
    def display(self):
        print("This class A")

class B(A):
    def display(self):
        print("This is class B")
        
a = A()
a.display()
b = B()
b.display()