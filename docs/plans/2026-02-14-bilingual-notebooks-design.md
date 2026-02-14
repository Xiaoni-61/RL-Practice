# Notebooks 双语化设计方案

## 概述

将所有 Jupyter notebooks 实现中英文双语版本，统一语言风格。

## 目录结构

```
notebooks/
├── en/                              # 英文版本
│   ├── 01_bellman_equation.ipynb
│   ├── 02_policy_iteration.ipynb
│   ├── 03_value_iteration.ipynb
│   ├── 04_monte_carlo.ipynb
│   ├── 05_td_learning.ipynb
│   └── 06_eligibility_traces.ipynb
│
└── zh/                              # 中文版本
    ├── 01_bellman_equation.ipynb
    ├── 02_policy_iteration.ipynb
    ├── 03_value_iteration.ipynb
    ├── 04_monte_carlo.ipynb
    ├── 05_td_learning.ipynb
    └── 06_eligibility_traces.ipynb
```

## 翻译规则

### 需要翻译的内容

| 元素 | 英文版 | 中文版 |
|------|--------|--------|
| Markdown 标题/说明 | 英文 | 中文 |
| `print()` 输出文字 | 英文 | 中文 |
| `plot_xxx(..., title="...")` | 英文 | 中文 |
| 代码注释（Markdown 中解释代码的） | 英文 | 中文 |

### 保持不变的内容

| 元素 | 说明 |
|------|------|
| 函数名/变量名 | 统一英文，如 `policy_evaluation` |
| 代码行内注释 | 统一英文，如 `# Initialize policy` |
| 数学公式 | LaTeX 不变 |
| import 语句 | 不变 |

### 示例对比

**Markdown 翻译：**
```markdown
# 英文版
## 1. Policy Evaluation
We use iterative policy evaluation to compute V(s).

# 中文版
## 1. 策略评估
我们使用迭代策略评估来计算 V(s)。
```

**代码输出翻译：**
```python
# 英文版
print(f"Environment initialized with:")
plot_grid_values(V, env.height, env.width, title="Optimal State Values")

# 中文版
print(f"环境初始化完成：")
plot_grid_values(V, env.height, env.width, title="最优状态值")
```

## 实现步骤

1. **创建目录结构**
   ```bash
   mkdir -p notebooks/en notebooks/zh
   ```

2. **迁移现有文件**
   - `01-03` → `en/`（现有英文版）
   - `04-06` → `zh/`（现有中文版）

3. **创建中文版 01-03**
   - 复制 `en/01-03` 到 `zh/`
   - 翻译 Markdown 文字
   - 翻译 print 输出和图表标题

4. **创建英文版 04-06**
   - 复制 `zh/04-06` 到 `en/`
   - 翻译 Markdown 文字为英文
   - 翻译 print 输出和图表标题为英文

5. **更新 CLAUDE.md**
   - 更新 notebooks 路径说明

6. **删除根目录旧文件**
   - 清理 `notebooks/` 根目录下的旧 notebook 文件

## 现有文件状态

| Notebook | 当前语言 | 目标 |
|----------|---------|------|
| 01_bellman_equation | 英文 | en/ + zh/ |
| 02_policy_iteration | 英文 | en/ + zh/ |
| 03_value_iteration | 英文 | en/ + zh/ |
| 04_monte_carlo | 中文 | en/ + zh/ |
| 05_td_learning | 中文 | en/ + zh/ |
| 06_eligibility_traces | 中文 | en/ + zh/ |
