from agent import Agent
class Mission:
    def __init__(self,mission_name:str,target:str,assigned_agent):
        self.mission_name=mission_name
        self.target=target
        self.assigned_agent=assigned_agent
    def __str__(self):
        return f"mission_name : {self.mission_name}, target : {self.target} assigned_agent {self.assigned_agent}"
    def briefing(self):
        print(f"mission_name : {self.mission_name}, target : {self.target} assigned_agent {self.assigned_agent}")

agent1=Agent("boby",10)
print(agent1)

mission1=Mission("a","b",agent1)
mission1.briefing()
