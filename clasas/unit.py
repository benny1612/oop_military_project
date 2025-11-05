from weapon import Weapon
from Soldier import Soldier
from strikeOption import StrikeOption,Tank,Drone
class Unit:
    def __init__(self,nema:str,commander:Soldier,soldiers:list[Soldier],strike:StrikeOption):
        self.nema=nema
        self.commander=commander
        self.soldiers=soldiers
        self.strike=strike
    def __str__(self):
        return f"unit name : {self.nema} , strike{self.strike}"
    def briefing(self):
        print(self,self.commander)
ozy=Weapon("ozy",5)
soldier1=Soldier("bob","private",ozy)
soldier2=Soldier("david","private",ozy)
commander=Soldier("bob","commander",ozy)
strike1=Tank("A",1)

strike2=Drone("B",2)
strikes=[strike1,strike2]

for s in strikes:
        # unit=Unit("kodcode",commander,[soldier1,soldier2],s.strike())
        # unit.briefing()
       
