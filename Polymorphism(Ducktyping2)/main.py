class Animal:
        def perform(self):
            print("animals are performing")
            
class Human:
    def perform(self):
        print("the humans are performing")
        
class Circus:
    def play(self, animal:Animal):
        animal.perform()
        
tiger = Animal()
mithun = Human()
c = Circus()        
c.play(tiger)
c.play(mithun)
