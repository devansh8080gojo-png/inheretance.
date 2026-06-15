class dad:
    def __init__(self,eyes,agresion):
        self.eyes=eyes
        self.agresion=agresion
        
    def display(self):
        print("Your eye colour is", self.eyes)
        print("You are agresive", self.agresion)
        
class kid(dad):
    def __init__(self, name, age, eyes, agresion):
        self.name=name
        self.age=age
        dad.__init__(self, eyes, agresion)
            
obj= kid ("Pengwin", 8, "blue", True)

obj.display()