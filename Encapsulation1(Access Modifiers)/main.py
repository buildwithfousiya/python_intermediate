class A:
    def __init__(self):
        self.a = 1    # Public
        self._b = 2   # Protected
        self.__c = 3  # Private
        
    def display(self):
        print(self.__c)
        
a = A()
print(a.a, a._b)
a.display()