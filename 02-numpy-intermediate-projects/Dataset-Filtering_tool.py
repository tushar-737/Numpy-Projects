import numpy as np

# Student marks
marks = np.array([45, 67, 82, 90, 55, 76, 30])

print("Marks:", marks)

# Filter students with marks > 70
high_scorers = marks[marks > 70]
print("Marks > 70:", high_scorers)

# Students who failed (<50)
failed = marks[marks < 50]
print("Failed Students Marks:", failed)