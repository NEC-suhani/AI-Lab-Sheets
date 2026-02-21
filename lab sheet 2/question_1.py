class VacuumCleanerReflexAgent:
    def __init__(self):
        self.location = "A"
        self.status = {"A": "Dirty", "B": "Dirty"}

    def senese(self, location):
        return self.status[location]

    def act(self, location, status):
        if status == "Dirty":
            print(f"Location {location} is Dirty. Cleaning...")
            self.status[location] = "Clean"
            return "Suck"
        elif location == "A":
            print(f"Location {location} is Clean. Moving to B...")
            return "Right"
        elif location == "B":
            print(f"Location {location} is Clean. Moving to A...")
            return "Left"

    def run(self, steps=4):
        locations = ["A", "B", "A", "B"]
        for i in range(steps):
            loc = locations[i % 2]
            status = self.senese(loc)
            action = self.act(loc, status)
            print(f"Step {i+1}: Location={loc}, Status={status}, Action={action}")
            print(f"Current State: {self.status}\n")

if __name__ == "__main__":
    agent = VacuumCleanerReflexAgent()
    agent.run()
