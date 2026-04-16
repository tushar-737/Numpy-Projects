import numpy as np

# Data (hours studied vs marks)
X = np.array([1, 2, 3, 4, 5])
Y = np.array([40, 50, 65, 70, 85])

# Calculate slope (m) and intercept (b)
n = len(X)

m = (n * np.sum(X * Y) - np.sum(X) * np.sum(Y)) / (n * np.sum(X**2) - (np.sum(X))**2)
b = (np.sum(Y) - m * np.sum(X)) / n

print("Slope (m):", m)
print("Intercept (b):", b)

# Predictions
Y_pred = m * X + b
print("Predicted Values:", Y_pred)