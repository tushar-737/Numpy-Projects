import numpy as np

# Sales data (rows = months, cols = products)
sales = np.array([
    [200, 150, 300],
    [220, 130, 310],
    [250, 170, 280],
    [300, 200, 350]
])

print("Sales Data:\n", sales)

# Total sales per product
total_sales = np.sum(sales, axis=0)
print("\nTotal Sales per Product:", total_sales)

# Best selling product
best_product = np.argmax(total_sales)
print("Best Selling Product Index:", best_product)

# Monthly revenue
monthly_revenue = np.sum(sales, axis=1)
print("Monthly Revenue:", monthly_revenue)
