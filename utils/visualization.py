
import matplotlib.pyplot as plt
import numpy as np

def plot_grid_values(values, height, width, title="State Values"):
    """
    Visualizes the value function on the grid.
    values: A dictionary or array mapping (x, y) -> value
    """
    grid = np.zeros((height, width))
    for x in range(height):
        for y in range(width):
            if isinstance(values, dict):
                grid[x, y] = values.get((x, y), 0)
            else:
                grid[x, y] = values[x, y]

    fig, ax = plt.subplots()
    im = ax.imshow(grid, cmap='coolwarm')

    for i in range(height):
        for j in range(width):
            text = ax.text(j, i, f"{grid[i, j]:.2f}",
                           ha="center", va="center", color="black")

    ax.set_title(title)
    fig.colorbar(im)
    plt.show()


def plot_policy(policy, env, title="Policy"):
    """
    用箭头可视化策略。
    policy: 2D array, policy[i][j] = action
    """
    action_arrows = {0: '↑', 1: '↓', 2: '←', 3: '→', 4: '○'}

    fig, ax = plt.subplots(figsize=(max(6, env.width * 0.5), max(4, env.height * 0.5)))

    # 绘制网格背景
    ax.set_xlim(-0.5, env.width - 0.5)
    ax.set_ylim(env.height - 0.5, -0.5)

    for i in range(env.height):
        for j in range(env.width):
            # 跳过障碍物和悬崖
            if hasattr(env, 'obstacles') and (i, j) in env.obstacles:
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, color='gray'))
                continue
            if hasattr(env, 'cliff') and (i, j) in env.cliff:
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, color='brown'))
                continue
            if hasattr(env, 'forbidden') and (i, j) in env.forbidden:
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, color='red', alpha=0.3))

            # 绘制箭头
            if hasattr(policy, 'shape'):
                action = policy[i, j]
            else:
                action = policy.get((i, j), 4)
            arrow = action_arrows.get(action, '?')
            ax.text(j, i, arrow, ha='center', va='center', fontsize=16)

    # 标记起点和终点
    ax.plot(env.start[1], env.start[0], 'go', markersize=12, label='Start')
    ax.plot(env.target[1], env.target[0], 'r*', markersize=15, label='Goal')

    ax.set_xticks(range(env.width))
    ax.set_yticks(range(env.height))
    ax.grid(True, alpha=0.3)
    ax.set_title(title)
    ax.legend(loc='upper right')
    plt.tight_layout()
    plt.show()


def plot_learning_curve(rewards, title="Learning Curve", window=10):
    """
    绘制学习曲线。
    rewards: list of episode rewards
    window: 平滑窗口大小
    """
    fig, ax = plt.subplots(figsize=(10, 4))

    episodes = range(len(rewards))
    ax.plot(episodes, rewards, alpha=0.3, label='Raw')

    # 平滑曲线
    if len(rewards) >= window:
        smoothed = np.convolve(rewards, np.ones(window)/window, mode='valid')
        ax.plot(range(window-1, len(rewards)), smoothed, label=f'Smoothed (w={window})')

    ax.set_xlabel('Episode')
    ax.set_ylabel('Total Reward')
    ax.set_title(title)
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def compare_learning_curves(results, title="Algorithm Comparison"):
    """
    对比多个算法的学习曲线。
    results: dict {name: rewards_list}
    """
    fig, ax = plt.subplots(figsize=(10, 5))

    for name, rewards in results.items():
        window = min(20, max(1, len(rewards) // 10))
        if len(rewards) >= window:
            smoothed = np.convolve(rewards, np.ones(window)/window, mode='valid')
            ax.plot(range(window-1, len(rewards)), smoothed, label=name)
        else:
            ax.plot(rewards, label=name)

    ax.set_xlabel('Episode')
    ax.set_ylabel('Total Reward')
    ax.set_title(title)
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
