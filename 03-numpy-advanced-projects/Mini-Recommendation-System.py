import numpy as np

# User-item matrix (rows = users, cols = movies)
data = np.array([
    [5, 3, 0, 1],
    [4, 0, 0, 1],
    [1, 1, 0, 5],
    [0, 0, 5, 4]
])

# Choose a user
user = data[0]

# Compute similarity with others
similarities = []

for other in data:
    dot = np.dot(user, other)
    norm = np.linalg.norm(user) * np.linalg.norm(other)
    similarities.append(dot / norm if norm != 0 else 0)

print("Similarities:", similarities)

# Recommend based on most similar user
most_similar = np.argmax(similarities[1:]) + 1
print("Most similar user index:", most_similar)