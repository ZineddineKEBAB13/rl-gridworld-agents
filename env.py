import random as rd


class World :

    def __init__(self,width = 20,height = 20,walls_pourcentage = 20,obsatcles_pourcentage = 5):
        self.width = width 
        self.height = height
        self.walls_pourcentage = walls_pourcentage
        self.obsatcles_pourcentage = obsatcles_pourcentage
        self.grid = [ "" for i in range(height)]
        for j in range(height):
            self.grid[j] = ["." for i in range(width)]
        self.add_walls()
        self.add_obstacles()
        
    def set_cell(self,x,y,value):
        self.grid[x][y] = value
    
    def add_walls(self):
        rd.seed(2)
        number_of_walls = (self.width * self.height * self.walls_pourcentage)//100
        for i in range(number_of_walls):
            x = rd.randint(0,self.height-1)
            y = rd.randint(0,self.width-1)
            self.set_cell(x,y,"#")

    def add_obstacles(self):
        rd.seed(10)
        number_of_obstacles = (self.width * self.height * self.obsatcles_pourcentage)//100
        for i in range(number_of_obstacles):
            x = rd.randint(0,self.height-1)
            y = rd.randint(0,self.width-1)
            self.set_cell(x,y,"O")

    def __str__(self):
        print("world : a grid of dimension " + str(self.height) + " x " + str(self.width))
        string = ""
        for i in range(self.height):
            for j in range(self.width) :
                string += str(self.grid[i][j]) + " "
            string += "\n"
        return string

    def get_width(self):
        return self.width

    def get_height(self):
        return self.height

    def get_grid(self):
        return self.grid

        
class State :
    def __init__(self,x_agent,y_agent):
        self.x_agent = x_agent
        self.y_agent = y_agent

    def get_agent_position(self):
        return (self.x_agent,self.y_agent)


class Action :
    def __init__(self,actions = ["up","down","left","right"]):
        self.actions = actions
        
    def get_actions(self):
        return self.actions


class Reward :
    def __init__(self,goal_reward = 100,obstacle_reward = -10,wall_reward = -5,step_reward = -1):
        self.goal_reward = goal_reward
        self.obstacle_rewward = obstacle_reward
        self.wall_reward = wall_rewards
        self.step_reward = step_reward
    
    def get_gaol_reward(self):
        return self.goal_reward
    
    def get_obstacle_reward(self):
        return self.obstacle_reward

    def get_wall_reward(self):
        return self.wall_reward

    def get_step_reward(self):
        return self.step_reward


def transition(state,action):
    x_agent,y_agent = state.get_agent_position()
    if action == "up":
        x_agent = x_agent - 1
    if action == "down":
        x_agent = x_agent + 1
    if action =="left":
        y_agent = y_agent - 1
    if action == "right":
        y_agent = y_agent + 1












world = World()
print(world)






        




