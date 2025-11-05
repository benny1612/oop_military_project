class StrikeOption:
    
    def __init__(self,name:str,ammo:int):
        self.name=name
        self.ammo=ammo
    
    def strike():
        pass
class Tank(StrikeOption):
    def __init__(self, name, ammo):
        super().__init__(name, ammo)
    def strike(self):
        print ('tank strike')
class Drone(StrikeOption):
    def __init__(self, name, ammo):
        super().__init__(name, ammo)
    def strike(self):
        print('drone strike')