import numpy as np

# Example vectors (user preferences)
A = np.array([1, 1, 0, 1])
B = np.array([1, 0, 1, 1])

# Cosine similarity
dot_product = np.dot(A, B)
norm_A = np.linalg.norm(A)
norm_B = np.linalg.norm(B)

similarity = dot_product / (norm_A * norm_B)

print("Cosine Similarity:", similarity)