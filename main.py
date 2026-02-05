from env import World ,Reward
from sarsaAgent import SarsaAgent

def display_path(world, path):
    grid = [row[:] for row in world.get_grid()] 
    for (x, y) in path:
        if grid[x][y] == ".": 
            grid[x][y] = "*"

    for i in range(world.get_height()):
        print(" ".join(grid[i]))

def main():
    world = World()
    reward = Reward()
    agent = SarsaAgent()
    agent.train_agent(world,reward,episodes = 1000)
    path = agent.run_trained_agent(world,reward)
    
    print("Path taken by the trained agent:")
    display_path(world, path)
    
if __name__ == "__main__":
    main()