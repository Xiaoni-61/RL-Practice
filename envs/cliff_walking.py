
class CliffWalkingEnv:
    """
    Cliff Walking 环境 (4x12 网格)

    ┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐
    │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │  row 0
    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │  row 1
    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │ . │  row 2
    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
    │ S │ C │ C │ C │ C │ C │ C │ C │ C │ C │ C │ G │  row 3
    └───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘

    S: Start (3,0), G: Goal (3,11), C: Cliff (悬崖)
    """

    def __init__(self, height=4, width=12):
        self.height = height
        self.width = width
        self.start = (height - 1, 0)      # (3, 0)
        self.target = (height - 1, width - 1)  # (3, 11)
        self.cliff = [(height - 1, j) for j in range(1, width - 1)]  # (3, 1) ~ (3, 10)

        # 0: Up, 1: Down, 2: Left, 3: Right
        self.action_space = [0, 1, 2, 3]
        self.action_names = {0: 'Up', 1: 'Down', 2: 'Left', 3: 'Right'}

        self.state = self.start

    def reset(self):
        self.state = self.start
        return self.state

    def step(self, action):
        x, y = self.state
        next_x, next_y = x, y

        if action == 0:      # Up
            next_x = x - 1
        elif action == 1:    # Down
            next_x = x + 1
        elif action == 2:    # Left
            next_y = y - 1
        elif action == 3:    # Right
            next_y = y + 1

        # 边界检查
        if next_x < 0 or next_x >= self.height or next_y < 0 or next_y >= self.width:
            next_x, next_y = x, y

        next_state = (next_x, next_y)

        # 奖励定义
        if next_state in self.cliff:
            reward = -100
            next_state = self.start  # 掉入悬崖，重置到起点
            done = False
        elif next_state == self.target:
            reward = -1
            done = True
        else:
            reward = -1  # 每步 -1，鼓励快速到达终点
            done = False

        self.state = next_state
        return self.state, reward, done

    def render(self):
        for i in range(self.height):
            row_str = ""
            for j in range(self.width):
                if (i, j) == self.state:
                    row_str += "A "
                elif (i, j) == self.target:
                    row_str += "G "
                elif (i, j) == self.start:
                    row_str += "S "
                elif (i, j) in self.cliff:
                    row_str += "C "
                else:
                    row_str += ". "
            print(row_str)
        print("-" * (self.width * 2))
