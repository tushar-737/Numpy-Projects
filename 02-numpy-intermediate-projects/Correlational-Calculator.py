import numpy as np

# Example data (hours studied vs marks)
hours = np.array([1, 2, 3, 4, 5])
marks = np.array([40, 50, 65, 70, 85])

# Correlation matrix
correlation_matrix = np.corrcoef(hours, marks)

print("Correlation Matrix:\n", correlation_matrix)

# Extract correlation value
correlation = correlation_matrix[0, 1]
print("Correlation between hours & marks:", correlation)