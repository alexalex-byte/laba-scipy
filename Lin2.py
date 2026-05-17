import numpy as np
import matplotlib.pyplot as plt

def solve_and_plot(fname):
    with open(fname) as f:
        lines = f.readlines()
    n = int(lines[0])
    A = np.array([list(map(float, lines[i].split())) for i in range(1, n + 1)])
    b = np.array(list(map(float, lines[n + 1].split())))
    x = np.linalg.solve(A, b)

    plt.bar(range(1, n + 1), x)
    plt.title(f"Решение {fname}")
    plt.savefig(f"{fname}.png")
    plt.show()
    return x

#solve_and_plot("scipy_2_small.txt")
solve_and_plot("scipy_2_large.txt")