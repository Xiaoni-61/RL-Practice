
class GridWorldEnv:
    def __init__(self, height=10, width=10, start=(0, 0), target=(9, 9), obstacles=None, forbidden=None, forbidden_reward=-100):
        self.height = height
        self.width = width
        self.start = start
        self.target = target
        self.obstacles = obstacles if obstacles else []
        self.forbidden = forbidden if forbidden else []
        self.forbidden_reward = forbidden_reward
        
        # 0: Up, 1: Down, 2: Left, 3: Right, 4: Stay
        self.action_space = [0, 1, 2, 3, 4] 
        self.action_names = {0: 'Up', 1: 'Down', 2: 'Left', 3: 'Right', 4: 'Stay'}
        
        self.state = self.start

    def reset(self):
        self.state = self.start
        return self.state

    def get_transition(self, state, action):
        """
        Returns the next state, reward, and done flag without modifying the environment state.
        Useful for model-based algorithms like Policy Iteration and Value Iteration.
        """
        x, y = state
        next_x, next_y = x, y

        if action == 0:   # Up
            next_x = x - 1
        elif action == 1: # Down
            next_x = x + 1
        elif action == 2: # Left
            next_y = y - 1
        elif action == 3: # Right
            next_y = y + 1
        elif action == 4: # Stay
            pass
        
        # Boundary check
        if next_x < 0 or next_x >= self.height or next_y < 0 or next_y >= self.width:
            next_x, next_y = x, y
        
        # Obstacle check
        if (next_x, next_y) in self.obstacles:
            next_x, next_y = x, y
            
        next_state = (next_x, next_y)
        
        # Reward definition
        if next_state == self.target:
            reward = 1
            done = True
        elif next_state in self.forbidden:
            reward = self.forbidden_reward
            done = False # Forbidden area is not terminal, but high penalty
        else:
            reward = 0
            done = False
            
        return next_state, reward, done

    def step(self, action):
        next_state, reward, done = self.get_transition(self.state, action)
        self.state = next_state
        return self.state, reward, done

    def render(self):
        for i in range(self.height):
            row_str = ""
            for j in range(self.width):
                if (i, j) == self.state:
                    row_str += "A " # Agent
                elif (i, j) == self.target:
                    row_str += "T " # Target
                elif (i, j) in self.obstacles:
                    row_str += "X " # Obstacle
                elif (i, j) in self.forbidden:
                    row_str += "F " # Forbidden
                else:
                    row_str += ". " # Empty
            print(row_str)
        print("-" * (self.width * 2))
