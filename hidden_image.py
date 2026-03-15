import numpy as np
import matplotlib.pyplot as plt

# Example: load from a .npy file
matrix = np.load("scrambled_matrix.npy")

print(matrix.shape)   # Always check the shape first
print(matrix.size)    # Total number of elements