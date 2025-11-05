from Soldier import Soldier
from weapon import Weapon
from unit import Unit
from strikeOption import StrikeOption,Tank,Drone
class Army:
    def __init__(self,units:list[Unit]):
        total_attacks=0
        self.units=units
    def attack_all(self):
        for a in self.units:
            a.strike.strike()
            
        
        


ozy=Weapon("ozy",5)
soldier1=Soldier("bob","private",ozy)
soldier2=Soldier("david","private",ozy)
commander=Soldier("bob","commander",ozy)
strike1=Tank("A",1)

strike2=Drone("B",2)
unit1=Unit("kodcode",commander,[soldier1,soldier2],strike1)
unit2=Unit("kodcode2",commander,[soldier1,soldier2],strike2)
army=Army([unit1,unit2])

army.attack_all()      
        
    