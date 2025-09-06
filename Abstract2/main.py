from abc import ABC,abstractmethod
class Computer(ABC):
    @abstractmethod
    def process(self):
        pass
    
class Laptop(Computer):
    def process(self):
        print("it's running")
    
class Whiteboard:
    def write(self):
        print("it's writing")
        
class Programmer:
    def work(self,com):
        print("Solving bugs")
        lap.process()
        wh.write()
        
    
lap = Laptop()
#lap.process()
wh = Whiteboard()
#wh.write()
pro = Programmer()
pro.work(lap)

    