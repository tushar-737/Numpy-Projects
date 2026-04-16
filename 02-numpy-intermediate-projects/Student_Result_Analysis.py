import numpy as np

# Sample dataset (marks of 5 students in 3 subjects)
marks = np.array([
    [85, 78, 92],
    [70, 88, 80],
    [60, 65, 58],
    [90, 92, 94],
    [75, 70, 72]
])

print("Marks:\n", marks)

# Average per student
avg_marks = np.mean(marks, axis=1)
print("\nAverage Marks:", avg_marks)

# Topper
topper_index = np.argmax(avg_marks)
print("Topper Student Index:", topper_index)
print("Topper Marks:", marks[topper_index])

# Pass/Fail (pass if avg >= 60)
result = np.where(avg_marks >= 60, "Pass", "Fail")
print("Result:", result)
