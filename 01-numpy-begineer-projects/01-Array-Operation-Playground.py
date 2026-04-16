import numpy as np

# Creating arrays
one_d = np.array([1, 2, 3, 4])
two_d = np.array([[1, 2, 3], [4, 5, 6]])
three_d = np.array([[[1, 2]], [[3, 4]], [[5, 6]]])

print("1-D Array:\n", one_d)
print("2-D Array:\n", two_d)
print("3-D Array:\n", three_d)

# Reshaping arrays
reshape_1 = one_d.reshape(2, 2)
reshape_2 = two_d.reshape(-1)  # better practice than fixed size

print("\nReshape 1D -> 2D:\n", reshape_1)
print("Reshape 2D -> 1D:\n", reshape_2)

# Indexing
print("\nIndexing:")
print("Last element:", one_d[-1])
print("Second last element:", one_d[-2])

# Slicing
print("\nSlicing:")
print("1D slice (0:2):", one_d[0:2])
print("2D slice (row 0, col 1):", two_d[0, 1])

# Flattening
print("\nFlattened Array:", two_d.flatten())