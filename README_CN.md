[English](README.md) | [中文](README_CN.md)

# RL-Practice

这个项目记录了我学习强化学习算法的历程，基于西湖大学的"强化学习的数学基础"课程。

## 项目结构

```
RL-Practice/
├── envs/                    # 环境实现
│   ├── grid_world.py        # 可定制的网格世界环境
│   └── cliff_walking.py     # 经典悬崖行走环境
├── notebooks/               # Jupyter 笔记本（双语）
│   ├── en/                  # 英文版
│   └── zh/                  # 中文版
├── utils/                   # 可视化辅助工具
└── docs/                    # 设计文档
```

## 学习路径

| 章节 | 主题 | 类型 |
|------|------|------|
| 01 | [贝尔曼方程](notebooks/zh/01_bellman_equation.ipynb) | 基于模型 |
| 02 | [策略迭代](notebooks/zh/02_policy_iteration.ipynb) | 基于模型 |
| 03 | [值迭代](notebooks/zh/03_value_iteration.ipynb) | 基于模型 |
| 04 | [蒙特卡洛方法](notebooks/zh/04_monte_carlo.ipynb) | 无模型 |
| 05 | [时序差分学习](notebooks/zh/05_td_learning.ipynb)（SARSA、Q-Learning） | 无模型 |
| 06 | [资格迹](notebooks/zh/06_eligibility_traces.ipynb)（Sarsa(λ)、Q(λ)） | 无模型 |

## 使用方法

1. 创建虚拟环境并安装依赖：
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. 启动 Jupyter Lab：
   ```bash
   jupyter lab
   ```

3. 打开 `notebooks/zh/`（中文）或 `notebooks/en/`（英文）中的笔记本

## 环境

### GridWorld（网格世界）
可定制的网格环境，包含障碍物、禁止区域和目标。
- 动作：上、下、左、右、停留
- 用途：基于模型的算法（策略/值迭代）

### Cliff Walking（悬崖行走）
经典的 4×12 网格，用于对比 on-policy 和 off-policy 算法。
- SARSA 学习安全路径（探索时避开悬崖）
- Q-Learning 学习最优路径（沿悬崖边缘）

## 参考资料

- [强化学习的数学基础](https://www.westlake.edu.cn/) - 西湖大学
- Reinforcement Learning: An Introduction (Sutton & Barto)
