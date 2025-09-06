class Vehicle:
    def __init__(self, company, model, color, engine, fuel):
        self.company = company
        self.model = model
        self.color = color
        self.engine = engine
        self.fuel = fuel
    def start_engine(self):
        print("starting engine")
    def change_gear(self):
        print("changing gear")
        
class Car(Vehicle):
    def open_sunroof(self):
        print("opening sunroof")
        
c = Car("bmw", "x5", "black", "2800", "diesel")
c.start_engine()
c.change_gear()
c.open_sunroof()
        
    