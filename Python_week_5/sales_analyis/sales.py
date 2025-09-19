import pandas as pd
import matplotlib.pyplot as plt

# ========================
# Part A – Python Basics
# ========================

# 1. List operations
numbers = [10, 20, 5, 40, 30]
print("Max:", max(numbers))
print("Min:", min(numbers))
print("Sum:", sum(numbers))
print("Average:", sum(numbers)/len(numbers))

# 2. Word frequency
sentence = "Python is great and Python is powerful"
words = sentence.split()
frequency = {}
for w in words:
    frequency[w] = frequency.get(w, 0) + 1
print("Word Frequency:", frequency)

# 3. Prime check
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

print("Prime check 7:", is_prime(7))
print("Prime check 10:", is_prime(10))

# ========================
# Part C – Data Manipulation (Pandas)
# ========================

# Load dataset (use your CSV file)
df = pd.read_csv("sales_data.csv")

# Clean missing values
df = df.dropna()

# Create TotalAmount
df["TotalAmount"] = df["Quantity"] * df["Price"]

# Group by Product revenue
product_revenue = df.groupby("Product")["TotalAmount"].sum().reset_index()
print("\nTotal Revenue per Product:\n", product_revenue)

# Find month with highest sales
df["SaleDate"] = pd.to_datetime(df["SaleDate"])
df["Month"] = df["SaleDate"].dt.to_period("M")
monthly_sales = df.groupby("Month")["TotalAmount"].sum().reset_index()
best_month = monthly_sales.loc[monthly_sales["TotalAmount"].idxmax()]
print("\nMonth with Highest Sales:\n", best_month)

# ========================
# Part D – Visualization (Matplotlib)
# ========================

# 1. Bar Chart – Total Revenue per Product
plt.figure(figsize=(8,5))
plt.bar(product_revenue["Product"], product_revenue["TotalAmount"])
plt.title("Total Revenue per Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Line Chart – Monthly Sales Trends
plt.figure(figsize=(8,5))
plt.plot(monthly_sales["Month"].astype(str), monthly_sales["TotalAmount"], marker="o")
plt.title("Monthly Sales Trends")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Pie Chart – Contribution by Product
plt.figure(figsize=(7,7))
plt.pie(product_revenue["TotalAmount"], labels=product_revenue["Product"],
        autopct="%1.1f%%", startangle=140)
plt.title("Product Contribution to Total Sales")
plt.show()

# 4. Scatter Plot – Quantity vs TotalAmount
plt.figure(figsize=(8,5))
plt.scatter(df["Quantity"], df["TotalAmount"], alpha=0.7)
plt.title("Quantity vs TotalAmount")
plt.xlabel("Quantity")
plt.ylabel("TotalAmount")
plt.tight_layout()
plt.show()
