import math
from random import random

cordinateArray = [[(0,0), (0,1), (0,2), (0,3), (0,4), (0,5)],
                  [(1,0), (1,1), (1,2), (1,3), (1,4), (1,5)],
                  [(2,0), (2,1), (2,2), (2,3), (2,4), (2,5)],
                  [(3,0), (3,1), (3,2), (3,3), (3,4), (3,5)],
                  [(4,0), (4,1), (4,2), (4,3), (4,4), (4,5)],
                  [(5,0), (5,1), (5,2), (5,3), (5,4), (5,5)],]

class GoalAgent:
    def __init__(self):
        self.currentPosition = (0,0)
        self.goalPosition = (5,5)
        self.path = []
    def move_towards_goal(self):
        x, y = self.currentPosition
        goal_x, goal_y = self.goalPosition
        
        random_num = math.floor(random() * 6)
        
        
        if random_num == 0: # forward
            
            # Move horizontally
            if x < goal_x:
                x += 1
            elif x > goal_x:
                x -= 1
            # Move vertically
            elif y < goal_y:
                y += 1
            elif y > goal_y:
                y -= 1
                
        elif random_num == 1:
            # Move horizontally
            if x > goal_x:
                x -= 1
            elif x < goal_x:
                x += 1
            # Move vertically
            elif y > goal_y:
                y -= 1
            elif y < goal_y:
                y += 1
            
            
        elif random_num == 2:
            # Move vertically
            if y < goal_y:
                y += 1
            elif y > goal_y:
                y -= 1
            # Move horizontally
            elif x < goal_x:
                x += 1
            elif x > goal_x:
                x -= 1

        elif random_num == 3:
            # Move vertically
            if y > goal_y:
                y -= 1
            elif y < goal_y:
                y += 1
            # Move horizontally
            elif x > goal_x:
                x -= 1
            elif x < goal_x:
                x += 1


        elif random_num == 4: # diagonally
            # Move horizontally
            if x < goal_x:
                x += 1
            elif x > goal_x:
                x -= 1
            # Move vertically
            if y < goal_y:
                y += 1
            elif y > goal_y:
                y -= 1

        else: # diagonally
            # Move horizontally
            if x > goal_x:
                x -= 1
            elif x < goal_x:
                x += 1
            # Move vertically
            if y > goal_y:
                y -= 1
            elif y < goal_y:
                y += 1

        self.currentPosition = (x,y)
        print("Random Number:", random_num)
        print(self.currentPosition)
        print()
        self.path.append(self.currentPosition)
    def reached_goal(self):
        return self.currentPosition == self.goalPosition
    def get_path(self):
        return self.path
    
agent = GoalAgent()
while not agent.reached_goal():
    agent.move_towards_goal()
print("Path taken to reach the goal:", agent.get_path())

    
    
    
    