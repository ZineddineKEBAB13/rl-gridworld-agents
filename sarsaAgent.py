from env import transition,get_possible_actions
import random as rd

class SarsaAgent :
    def __init__(self,alpha = 0.1,gamma = 0.9,epsilon = 0.5):
        self.alpha = alpha 
        self.gamma = gamma
        self.epsilon = epsilon
        self.Q = {}
    
    def get_Q_table(self):
        return self.Q

    def get_Q(self,state,action):
        if (state,action) not in self.Q :
            self.Q[(state,action)] = 0
        return self.Q[(state,action)]
    
    def best_action(self, state):
        actions = get_possible_actions()
        q_values = [self.get_Q(state, action) for action in actions]
        max_q = max(q_values)
        best_actions = [action for action, q in zip(actions, q_values) if q == max_q]
        return rd.choice(best_actions)

    def choose_action(self,state):
        actions = get_possible_actions()
        if rd.random() < self.epsilon :
            return rd.choice(actions)
        else :
            return self.best_action(state)
    
    def update(self,state,action,reward,next_state,next_action):
        self.Q[(state,action)] = self.get_Q(state,action) + self.alpha * (reward + (self.gamma * self.get_Q(next_state,next_action)) - self.get_Q(state,action))

    def train_agent(self,world,reward_obj,episodes,max_steps = 1000):
        for episode in range(episodes):
            state = world.get_initial_state()
            action = self.choose_action(state)
            done = False
            nb_steps = 0
            while not done and nb_steps < max_steps:
                print(f"Episode {episode + 1}, Step {nb_steps + 1}" )
                next_state ,reward = transition(state,action,reward_obj,world)
                next_action = self.choose_action(next_state)
                self.update(state,action,reward,next_state,next_action)
                state = next_state
                action = next_action
                if state.type_state == "G" :
                    done = True
                nb_steps += 1
            print(f"Finished episode {episode + 1}")
    
    def run_trained_agent(self,world,reward_obj):
        state = world.get_initial_state()
        path = [state.get_agent_position()]
        done = False
        while not done :
            action = self.best_action(state) 
            next_state, reward = transition(state, action, reward_obj, world)
            state = next_state
            path.append(state.get_agent_position())
            if state.get_type_state() == "G" :
                done = True

        return path