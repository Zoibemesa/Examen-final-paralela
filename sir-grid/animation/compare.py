import numpy as np
import matplotlib.pyplot as plt
import imageio

N = 100
DAYS = 50

beta = 0.3
gamma = 0.05
mu = 0.01

grid = np.zeros((N,N), dtype=int)
grid[N//2, N//2] = 1

frames = []

for _ in range(DAYS):
    new = grid.copy()

    for i in range(1, N-1):
        for j in range(1, N-1):

            if grid[i,j] == 0:
                infected = np.sum(grid[i-1:i+2, j-1:j+2] == 1)
                if infected > 0 and np.random.rand() < 1 - (1-beta)**infected:
                    new[i,j] = 1

            elif grid[i,j] == 1:
                r = np.random.rand()
                if r < gamma:
                    new[i,j] = 2
                elif r < gamma + mu:
                    new[i,j] = 3

    grid = new

    fig, ax = plt.subplots()
    ax.imshow(grid)
    ax.set_title("SIR Simulation")

    fig.canvas.draw()
    image = np.asarray(fig.canvas.buffer_rgba())

    frames.append(image)
    plt.close()

imageio.mimsave("sir.gif", frames, fps=5)
