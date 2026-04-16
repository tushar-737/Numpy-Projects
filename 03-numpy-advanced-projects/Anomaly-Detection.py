import numpy as np

# Dataset
data = np.array([10, 12, 11, 13, 12, 100, 11, 10])

mean = np.mean(data)
std = np.std(data)

print("Mean:", mean)
print("Std Dev:", std)

# Detect anomalies (z-score method)
threshold = 2
anomalies = data[np.abs((data - mean) / std) > threshold]

print("Anomalies:", anomalies)