class Robot:
    # The __init__ method initializes the attributes of the class
    def __init__(self, name):
        self.name = name

    # Method for the robot to introduce itself
    def introduce(self):
        print(f"Hello Harsh! I am a robot, and my name is {self.name}.")

# Creating objects (instances) of the Robot class for Tom and Jerry
robot1 = Robot("Tom")
robot2 = Robot("Jerry")

# Calling the introduce method for both robots
robot1.introduce()
robot2.introduce()