import numpy as np

# Random integers (marks)
marks = np.random.randint(0, 101, size=10)
print("Student Marks:", marks)

# Random float data (heights in meters)
heights = np.random.uniform(1.5, 2.0, size=5)
print("Heights:", heights)

# Normal distribution (weights)
weights = np.random.normal(loc=65, scale=10, size=5)
print("Weights:", weights)