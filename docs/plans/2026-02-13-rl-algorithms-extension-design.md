# RL 算法扩展设计方案

## 概述

为 RL-Practice 项目添加 Model-Free 强化学习算法实现，包括 Monte Carlo、Temporal Difference 和 Eligibility Traces。

## 文件结构

```
envs/
├── grid_world.py          # 现有
├── cliff_walking.py       # 新增：悬崖行走环境
└── __init__.py

notebooks/
├── 01_bellman_equation.ipynb     # 现有
├── 02_policy_iteration.ipynb     # 现有
├── 03_value_iteration.ipynb      # 现有
├── 04_monte_carlo.ipynb          # 新增
├── 05_td_learning.ipynb          # 新增
└── 06_eligibility_traces.ipynb   # 新增

utils/
├── visualization.py       # 扩展
└── __init__.py
```

## Cliff Walking 环境

4×12 网格：
- 起点 S(3,0)，终点 G(3,11)
- 悬崖区域 row=3, col=1~10，落入 reward=-100 并重置
- 每步 reward=-1
- 动作：上、下、左、右

用于对比 SARSA（安全路径）vs Q-Learning（最优但风险路径）

## 算法

### Notebook 04 - Monte Carlo

**MC Prediction**
$$V(s) \leftarrow \frac{1}{N(s)} \sum_{i=1}^{N(s)} G_i(s)$$

**MC Control (ε-greedy)**
$$Q(s,a) \leftarrow Q(s,a) + \alpha [G_t - Q(s,a)]$$

### Notebook 05 - TD Learning

**SARSA (On-policy)**
$$Q(s,a) \leftarrow Q(s,a) + \alpha [r + \gamma Q(s',a') - Q(s,a)]$$

**Q-Learning (Off-policy)**
$$Q(s,a) \leftarrow Q(s,a) + \alpha [r + \gamma \max_{a'} Q(s',a') - Q(s,a)]$$

### Notebook 06 - Eligibility Traces

**Sarsa(λ)**
$$E(s,a) \leftarrow \gamma \lambda E(s,a) + \mathbf{1}(S_t=s, A_t=a)$$
$$Q(s,a) \leftarrow Q(s,a) + \alpha \delta_t E(s,a)$$

## 代码风格

- 每个算法独立函数，参数清晰
- 公式与代码对照
- 避免过度抽象

## 可视化

扩展 `utils/visualization.py`：
- `plot_policy(policy, env)` - 策略箭头
- `plot_q_values(Q, env)` - Q值热力图
- `plot_learning_curve(rewards_history)` - 训练曲线
