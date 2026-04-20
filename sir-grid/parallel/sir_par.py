import numpy as np
import time
from multiprocessing import Pool

N = 300
DAYS = 100

beta = 0.3
gamma = 0.05
mu = 0.01

def initialize():
    grid = np.zeros((N, N), dtype=np.int8)
    grid[N//2, N//2] = 1
    return grid

def update_block(block):
    new_block = block.copy()
    infected_count = 0

    for i in range(1, block.shape[0]-1):
        for j in range(1, block.shape[1]-1):

            if block[i, j] == 0:
                neighbors = block[i-1:i+2, j-1:j+2]
                infected = np.sum(neighbors == 1)

                if infected > 0 and np.random.rand() < 1 - (1 - beta)**infected:
                    new_block[i, j] = 1

            elif block[i, j] == 1:
                infected_count += 1
                r = np.random.rand()
                if r < gamma:
                    new_block[i, j] = 2
                elif r < gamma + mu:
                    new_block[i, j] = 3

    return new_block[1:-1, 1:-1], infected_count

def split_grid(grid, cores):
    chunks = np.array_split(grid, cores, axis=0)
    blocks = []

    for i in range(len(chunks)):
        top = chunks[i-1][-1:] if i > 0 else chunks[i][0:1]
        bottom = chunks[i+1][0:1] if i < len(chunks)-1 else chunks[i][-1:]

        block = np.vstack([top, chunks[i], bottom])
        block = np.pad(block, ((0,0),(1,1)), mode='edge')

        blocks.append(block)

    return blocks

def run_parallel(cores):
    grid = initialize()
    pool = Pool(cores)

    total_infected = 0
    start = time.time()

    for _ in range(DAYS):
        blocks = split_grid(grid, cores)
        results = pool.map(update_block, blocks)

        grids = [r[0] for r in results]
        counts = [r[1] for r in results]

        grid = np.vstack(grids)
        total_infected += sum(counts)

    pool.close()
    pool.join()

    end = time.time()

    R0 = total_infected / (N*N)

    return end - start, R0

if __name__ == "__main__":
    print("cores,time,R0")
    for c in [1,2,4,8]:
        t, r0 = run_parallel(c)
        print(f"{c},{t:.4f},{r0:.4f}")
