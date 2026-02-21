class ModelBasedVacuumAgent:
    def __init__(self):
        self.model = {"A": None, "B": None} # None means unknown
        self.last_action = None
        self.location = "A"
        # Actual environment (unknown to agent initially)
        self.env_status = {"A": "Dirty", "B": "Dirty"}

    def update_state(self, status):
        self.model[self.location] = status

    def decide_action(self):
        # Efficiency: If both known to be clean, stop or idle
        if self.model["A"] == "Clean" and self.model["B"] == "Clean":
            return "Idle"
        
        status = self.env_status[self.location]
        self.update_state(status)

        if status == "Dirty":
            return "Suck"
        elif self.location == "A":
            return "Right"
        elif self.location == "B":
            return "Left"

    def run(self, steps=6):
        print("Starting Model-Based Vacuum Cleaner Agent...")
        for i in range(steps):
            action = self.decide_action()
            print(f"Step {i+1}: Location={self.location}, Perceived Status={self.model[self.location]}, Action={action}")
            
            if action == "Suck":
                self.env_status[self.location] = "Clean"
                self.model[self.location] = "Clean"
            elif action == "Right":
                self.location = "B"
            elif action == "Left":
                self.location = "A"
            elif action == "Idle":
                print("Environment is clean according to model. Shuting down.")
                break
            print(f"Actual Env: {self.env_status}\n")

if __name__ == "__main__":
    agent = ModelBasedVacuumAgent()
    agent.run()

"""
Arguments for improvement:
1. Efficiency: The agent keeps track of which locations it has already cleaned. 
   Once the model shows all rooms are clean, it can stop (Idle) rather than 
   perpetually moving between rooms like a simple reflex agent.
2. Stability: It doesn't rely solely on the current percept; it uses history 
   to make informed decisions about the entire environment state.
"""
