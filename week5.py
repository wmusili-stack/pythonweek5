#Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
class LifePlanner:
    #Add attributes and methods to bring the class to life!
    def __init__(self, name, age, goals):
        self.name = name
        self.age = age
        self.goals = goals

    def add_goal(self, goal):
        self.goals.append(goal)

    def display_goals(self):
        print(f"{self.name}'s Goals:")
        for goal in self.goals:
            print(f"- {goal}")

#Use constructors to initialize each object with unique values.
planner = LifePlanner("Alice", 30, ["Learn Python", "Travel the world"])
planner.add_goal("Start a business")

#Add an inheritance layer to explore polymorphism or encapsulation.
class AdvancedLifePlanner(LifePlanner):
    def __init__(self, name, age, goals, milestones):
        super().__init__(name, age, goals)
        self.milestones = milestones

    def add_milestone(self, milestone):
        self.milestones.append(milestone)

    def display_milestones(self):
        print(f"{self.name}'s Milestones:")
        for milestone in self.milestones:
            print(f"- {milestone}")