import numpy as np
import matplotlib.pyplot as plt

matrix = np.load(r"C:/Users/thris/Downloads/encoded_array.npy")

side = int(np.sqrt(matrix.size))
matrix = matrix.reshape(side, side)

plt.figure(figsize=(6,6))
plt.imshow(matrix, cmap='gray')
plt.title("Decoded Secret Image", fontsize=14)
plt.axis('off')
plt.show()



