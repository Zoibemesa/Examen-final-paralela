import numpy as np
import time

N = 1000
DAYS = 365

beta = 0.3
gamma = 0.05
mu = 0.01

def initialize():
    grid = np.zeros((N, N), dtype=np.int8)
    grid[N//2, N//2] = 1
    return grid

def step(grid):
    new_grid = grid.copy()

    for i in range(1, N-1):
        for j in range(1, N-1):

            if grid[i, j] == 0:
                neighbors = grid[i-1:i+2, j-1:j+2]
                infected = np.sum(neighbors == 1)

                if infected > 0 and np.random.rand() < 1 - (1 - beta)**infected:
                    new_grid[i, j] = 1

            elif grid[i, j] == 1:
                r = np.random.rand()
                if r < gamma:
                    new_grid[i, j] = 2
                elif r < gamma + mu:
                    new_grid[i, j] = 3

    return new_grid

def run():
    grid = initialize()
    infected_total = 0

    start = time.time()

    for _ in range(DAYS):
        grid = step(grid)
        infected_total += np.sum(grid == 1)

    end = time.time()

    print("Tiempo secuencial:", end - start)

if __name__ == "__main__":
    run()
