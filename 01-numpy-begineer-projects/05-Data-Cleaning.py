import numpy as np

# Dataset with missing values
data = np.array([10, 20, np.nan, 40, np.nan, 60])

print("Original Data:", data)

# Remove NaN values
cleaned = data[~np.isnan(data)]
print("Removed NaN:", cleaned)

# Replace NaN with mean
mean_value = np.nanmean(data)
filled = np.where(np.isnan(data), mean_value, data)

print("Filled Data:", filled)