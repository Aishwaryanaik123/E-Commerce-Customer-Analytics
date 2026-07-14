import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("D:\\E-Commerce Customer Analytics\\Dataset\\cleaned_data.csv")

# Sales by Category

sales_category = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
sales_category.plot(kind="bar", color="skyblue")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.show()

# Sales by City
sales_city = df.groupby("City")["Sales"].sum()

plt.figure(figsize=(8,5))
sales_city.plot(kind="bar", color = "orange")
plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("sales")
plt.xticks(rotation = 30)
plt.show()


# Profit by category
Profit_Category = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8,5))
Profit_Category.plot(kind="bar",color="green")
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.xticks(rotation=0)
plt.show()

# top 10 customers
top_customers = df.groupby("CustomerName")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top_customers.plot(kind="bar", color="purple")
plt.title("Top 10 Customers")
plt.xlabel("Customer")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.show()

# top 10 products
top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top_products.plot(kind="bar", color="red")
plt.title("Top 10 Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.show()

# Gender Distribution
gender = df["Gender"].value_counts()

plt.figure(figsize=(6,6))
gender.plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.show()

# Age Distribution
plt.figure(figsize=(8,5))
plt.hist(df["Age"], bins=10)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

#Payment Mode Distribution
payment = df["PaymentMode"].value_counts()

plt.figure(figsize=(6,6))
payment.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Mode Distribution")
plt.ylabel("")
plt.show()
