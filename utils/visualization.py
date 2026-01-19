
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
    
    # Loop over data dimensions and create text annotations.
    for i in range(height):
        for j in range(width):
            text = ax.text(j, i, f"{grid[i, j]:.2f}",
                           ha="center", va="center", color="black")

    ax.set_title(title)
    fig.colorbar(im)
    plt.show()
