class Vehicle:
    def start_engine(self):
        print("starting engine")
    def apply_break(self):
        print("applying break")
    def stop_engine(self):
        print("stopping engine")
    def change_gear(self):
        pass
    
        
class Car(Vehicle):
    def open_sunroof(self):
        print("opening sunroof")
    def change_gear(self):
        print("changing gear automatically")
        
class Truck(Vehicle):
    def load_vehicle(self):
        print("loading weight")
    def change_gear(self):
        print("changing gear manually")

c = Car()
t = Truck()
c.change_gear()
t.change_gear()
        