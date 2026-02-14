[English](README.md) | [中文](README_CN.md)

# RL-Practice

This project documents my learning journey of Reinforcement Learning algorithms, following the curriculum of "Mathematical Foundations of Reinforcement Learning" (Westlake University).

## Project Structure

```
RL-Practice/
├── envs/                    # Environment implementations
│   ├── grid_world.py        # Customizable Grid World environment
│   └── cliff_walking.py     # Classic Cliff Walking environment
├── notebooks/               # Jupyter notebooks (bilingual)
│   ├── en/                  # English versions
│   └── zh/                  # Chinese versions (中文版)
├── utils/                   # Helper functions for visualization
└── docs/                    # Design documents
```

## Learning Path

| Chapter | Topic | Type |
|---------|-------|------|
| 01 | [Bellman Equations](notebooks/en/01_bellman_equation.ipynb) | Model-based |
| 02 | [Policy Iteration](notebooks/en/02_policy_iteration.ipynb) | Model-based |
| 03 | [Value Iteration](notebooks/en/03_value_iteration.ipynb) | Model-based |
| 04 | [Monte Carlo Methods](notebooks/en/04_monte_carlo.ipynb) | Model-free |
| 05 | [Temporal Difference Learning](notebooks/en/05_td_learning.ipynb) (SARSA, Q-Learning) | Model-free |
| 06 | [Eligibility Traces](notebooks/en/06_eligibility_traces.ipynb) (Sarsa(λ), Q(λ)) | Model-free |

## Usage

1. Create virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Start Jupyter Lab:
   ```bash
   jupyter lab
   ```

3. Open notebooks in `notebooks/en/` (English) or `notebooks/zh/` (Chinese)

## Environments

### GridWorld
A customizable grid environment with obstacles, forbidden areas, and a target.
- Actions: Up, Down, Left, Right, Stay
- Used for: Model-based algorithms (Policy/Value Iteration)

### Cliff Walking
Classic 4×12 grid for comparing on-policy vs off-policy algorithms.
- SARSA learns the safe path (avoids cliff during exploration)
- Q-Learning learns the optimal path (along cliff edge)

## References

- [Mathematical Foundations of Reinforcement Learning](https://www.westlake.edu.cn/) - Westlake University
- Reinforcement Learning: An Introduction (Sutton & Barto)
