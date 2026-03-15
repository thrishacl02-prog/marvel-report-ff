import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Load and check shape
file = Path.home() / "Downloads" / "encoded_array.npy"
arr = np.load(file)

# If the face looked correct (but half) as a square, keep this:
n = arr.size
side = int(np.sqrt(n))
img_half = arr.reshape((side, side))

# Create the mirror
img_flipped = np.fliplr(img_half)

# Concatenate correctly (notice the double parentheses)
try:
    img_full = np.concatenate((img_half, img_flipped), axis=1)
    
    plt.figure(figsize=(8, 4))
    plt.imshow(img_full, cmap='gray')
    plt.title("Restored Full Face")
    plt.axis('off')
    plt.show()
except ValueError as e:
    print(f"Error during concatenation: {e}")
    print(f"Half shape: {img_half.shape}, Flipped shape: {img_flipped.shape}")