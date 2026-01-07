import numpy as np
from scipy.ndimage import label


# gets number of connected components

f = np.array([
    [1, 1, 1, 0, 0, 0, 0, 0],
    [1, 1, 1, 0, 1, 1, 0, 0],
    [1, 1, 1, 0, 1, 1, 0, 0],
    [1, 1, 1, 0, 0, 0, 1, 0],
    [1, 1, 1, 0, 0, 0, 1, 0],
    [1, 1, 1, 0, 0, 0, 1, 0],
    [1, 1, 1, 0, 0, 1, 0, 0],
    [1, 1, 1, 0, 0, 0, 0, 0],
], dtype=int)

L, n = label(f, structure=np.array([
    # this means 4-connectivity
    [0, 1, 0],
    [1, 1, 1],
    [0, 1, 0],
]))

print("Label Matrix (L):\n", L)
print("Number of Labels (n):", n)
print()


L, n = label(f, structure=np.array([
    # this means 8-connectivity
    [1, 1, 1],
    [1, 1, 1],
    [1, 1, 1],
]))

print("Label Matrix (L):\n", L)
print("Number of Labels (n):", n)
print()

# gets coordinates into r and c
r, c = np.where(L == 2)
print("Rows where L == 2: ", r)
print("Cols where L == 2: ", c)
print()

centroid = np.round([np.mean(r), np.mean(c)]).astype(int)
print("Centroid (rounded off): ", centroid)
