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
        self.add_initial_state()
        self.add_final_goal()
        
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

    def add_initial_state(self):
        rd.seed(20)
        while True:
            x = rd.randint(0,self.height-1)
            y = rd.randint(0,self.width-1)
            if self.grid[x][y] == "." :
                self.set_cell(x,y,"S")
                break
    
    def add_final_goal(self):
        rd.seed(30)
        while True:
            x = rd.randint(0,self.height-1)
            y = rd.randint(0,self.width-1)
            if self.grid[x][y] == "." :
                self.set_cell(x,y,"G")
                break

    def get_initial_state(self):
        for i in range(self.height):
            for j in range(self.width) :
                if self.grid[i][j] == "S" :
                    return State(i,j,"S")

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
    def __init__(self,x_agent,y_agent,type_state):
        self.x_agent = x_agent
        self.y_agent = y_agent
        self.type_state = type_state

    def get_agent_position(self):
        return (self.x_agent,self.y_agent)

    def get_type_state(self):
        return self.type_state

    def __repr__(self):
        return f"State({self.x_agent},{self.y_agent},{self.type_state})"

    def __eq__(self, other):
        if not isinstance(other, State):
            return False
        return (self.x_agent == other.x_agent) and (self.y_agent == other.y_agent)
    
    def __hash__(self):
        return hash((self.x_agent, self.y_agent))


class Reward :
    def __init__(self,goal_reward = 100,obstacle_reward = -50,wall_reward = -10,step_reward = -5):
        self.goal_reward = goal_reward
        self.obstacle_reward = obstacle_reward
        self.wall_reward = wall_reward
        self.step_reward = step_reward
    
    def get_goal_reward(self):
        return self.goal_reward
    
    def get_obstacle_reward(self):
        return self.obstacle_reward

    def get_wall_reward(self):
        return self.wall_reward

    def get_step_reward(self):
        return self.step_reward


def get_possible_actions():
    return ["up","down","left","right"]
    
def transition(state, action, reward, world):
    x, y = state.get_agent_position()
    h, w = world.get_height(), world.get_width()

    nx, ny = x, y
    if action == "up":
        nx = x - 1
    elif action == "down":
        nx = x + 1
    elif action == "left":
        ny = y - 1
    elif action == "right":
        ny = y + 1

    if nx < 0 or nx >= h or ny < 0 or ny >= w:
        return State(x, y, "."), reward.get_wall_reward()

    cell = world.get_grid()[nx][ny]

    if cell == "G":
        return State(nx, ny, "G"), reward.get_goal_reward()
    elif cell == "#":
        return State(x, y, "."), reward.get_wall_reward()
    elif cell == "O":
        return State(x, y, "."), reward.get_obstacle_reward()
    else:
        return State(nx, ny, "."), reward.get_step_reward()
