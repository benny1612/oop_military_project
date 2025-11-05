
class Weapon:
    total_weapons=0
    def __init__(self,name:str,ammo:int):
        self.name=name
        self.ammo=ammo
        Weapon.total_weapons+=1
    def __str__(self):
        return f"weapon : {self.name} , ammo : {self.ammo}"
    @classmethod
    def gat_total_weapon(cls):
        print(cls.total_weapons)
a=Weapon("ozy",5)

ozy=Weapon("ozy",5)
Weapon.gat_total_weapon()
