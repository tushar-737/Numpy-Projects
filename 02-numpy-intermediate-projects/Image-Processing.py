import numpy as np

# Simulated image (3x3 pixel grayscale)
image = np.array([
    [100, 150, 200],
    [50, 75, 125],
    [0, 25, 255]
])

print("Original Image:\n", image)

# Flip image horizontally
flipped = np.fliplr(image)
print("\nFlipped Image:\n", flipped)

# Crop (center 2x2)
cropped = image[0:2, 1:3]
print("\nCropped Image:\n", cropped)

# Normalize pixel values (0–1)
normalized = image / 255.0
print("\nNormalized Image:\n", normalized)