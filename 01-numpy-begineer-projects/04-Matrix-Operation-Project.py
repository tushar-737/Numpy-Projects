import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)

# Addition
print("Addition:\n", A + B)

# Multiplication
print("Matrix Multiplication:\n", np.dot(A, B))

# Transpose
print("Transpose of A:\n", A.T)

# Inverse
inverse_A = np.linalg.inv(A)
print("Inverse of A:\n", inverse_A)