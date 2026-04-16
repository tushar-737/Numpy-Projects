import numpy as np

# Data
X = np.array([1, 2, 3, 4, 5])
Y = np.array([40, 50, 65, 70, 85])

# Initialize parameters
m = 0
b = 0
learning_rate = 0.01
epochs = 1000

n = len(X)

# Training loop
for i in range(epochs):
    Y_pred = m * X + b
    
    # Derivatives
    dm = (-2/n) * np.sum(X * (Y - Y_pred))
    db = (-2/n) * np.sum(Y - Y_pred)
    
    # Update
    m = m - learning_rate * dm
    b = b - learning_rate * db

print("Trained Slope:", m)
print("Trained Intercept:", b)