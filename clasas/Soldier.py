from weapon import Weapon
ozy=Weapon("ozy",5)
class Soldier:
    def __init__(self,name:str,rank:str,weapon:Weapon):
        self.name=name
        self.rank=rank
        self.weapon=weapon
    def __str__(self):
         return f"Soldier name : {self.name} , rank : {self.rank} , : {self.weapon}"
    def report(self):
        print(self,self.weapon)
soldier1=Soldier("bob","private",ozy)

soldier1.report()
print(soldier1)
# print(soldier1)