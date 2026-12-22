# Bookstore Inventory and Analytics System
# Author: Prince Shah

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


#Loading Dataset

inventory = pd.read_csv("inventory_with_missing_values.csv")


sales = pd.read_csv("sales_with_missing_values.csv") 

print("Inventory Dataset:")
print(inventory)

print("\nSales Dataset:")
print(sales)


# MISSING VALUES HANDLING 

# Check 
print("\nMissing Values in Inventory:")
print(inventory.isna().sum())

print("\nMissing Values in Sales:")
print(sales.isna().sum())

# Fill missing values in inventory
inventory["Price"] = inventory["Price"].fillna(
    inventory["Price"].mean()
)

inventory["Quantity"] = inventory["Quantity"].fillna(
    inventory["Quantity"].median()
)

# Fill missing values in Sales
sales["Quantity Sold"] = sales["Quantity Sold"].fillna(
    sales["Quantity Sold"].median()
)

sales["Total Revenue"] = sales["Total Revenue"].fillna(
    sales["Total Revenue"].mean()
)

# Convert data types
inventory["Quantity"] = inventory["Quantity"].round().astype(int)
sales["Quantity Sold"] = sales["Quantity Sold"].round().astype(int)

# Check missing values again
print("\nMissing Values After Handling:")
print(inventory.isna().sum())
print(sales.isna().sum())


#OOP creating class

class Bookstore:

    def __init__(self, inventory, sales):
        self.inventory = inventory
        self.sales = sales

    def show_inventory(self):
        print("\nBOOK INVENTORY")
        print(self.inventory.to_string(index=False))

    def add_book(self, title, author, genre, price, quantity):
        if price <= 0 or quantity < 0:
            print("Invalid price or quantity!")
            return

        new_book = {
            "Title": title,
            "Author": author,
            "Genre": genre,
            "Price": price,
            "Quantity": quantity
        }

        self.inventory.loc[len(self.inventory)] = new_book
        print("Book added successfully!")

    def remove_book(self, title):
        if title in self.inventory["Title"].values:
            self.inventory = self.inventory[
                self.inventory["Title"] != title
            ].reset_index(drop=True)
            print("Book removed successfully!")
        else:
            print("Book not found!")

    def update_inventory(self, title, quantity):
        if quantity < 0:
            print("Invalid quantity!")
            return

        if title in self.inventory["Title"].values:
            self.inventory.loc[
                self.inventory["Title"] == title, "Quantity"
            ] = quantity
            print("Stock updated successfully!")
        else:
            print("Book not found!")

    def record_sale(self, title, quantity):
        book = self.inventory["Title"] == title

        if not book.any():
            print("Book not found!")
            return

        stock = self.inventory.loc[book, "Quantity"].iloc[0]
        price = self.inventory.loc[book, "Price"].iloc[0]

        if quantity <= 0 or quantity > stock:
            print("Invalid quantity or insufficient stock!")
            return

        self.inventory.loc[book, "Quantity"] -= quantity
        revenue = price * quantity

        new_sale = {
            "Date": pd.Timestamp.today(),
            "Title": title,
            "Quantity Sold": quantity,
            "Total Revenue": revenue
        }

        self.sales.loc[len(self.sales)] = new_sale
        print("Sale recorded successfully!")
        print("Total Revenue:", revenue)

    def generate_report(self):
        print("\nSALES REPORT")
        print("Total Books Sold:", self.sales["Quantity Sold"].sum())
        print("Total Revenue:", self.sales["Total Revenue"].sum())


#creating bookstore
store = Bookstore(inventory, sales)



store.show_inventory()


store.add_book("Data Science Basics", "A. Kumar", "Programming", 420, 8)


store.update_inventory("The Alchemist", 22)


# Record a sale
store.record_sale("The Alchemist", 2)

# Show updated


store.show_inventory()
print("\nSALES RECORDS")
print(store.sales.to_string(index=False))


# ----------- DATA ANALYSIS -----------

print("\nINVENTORY ANALYSIS")
print("Total Different Books:", len(store.inventory))
print("Total Available Stock:", store.inventory["Quantity"].sum())
print("Average Book Price:", store.inventory["Price"].mean())
print("Median Book Price:", store.inventory["Price"].median())

print("\nSALES ANALYSIS")
store.generate_report()
print("Average Sale Revenue:", store.sales["Total Revenue"].mean())

print("\nNUMPY OPERATIONS")
print("Highest Book Price:", np.max(store.inventory["Price"]))
print("Lowest Book Price:", np.min(store.inventory["Price"]))
print("Average Stock:", np.mean(store.inventory["Quantity"]))


# -----SALES BY BOOK ------

book_sales = store.sales.groupby("Title")["Quantity Sold"].sum()
print("\nBOOK-WISE SALES")
print(book_sales)


# -------------------- VISUALIZATIONS --------------------

# Bar Chart
plt.figure(figsize=(9, 5))
book_sales.plot(kind="bar")
plt.title("Books Sold by Title")
plt.xlabel("Book Title")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()


# Line Graph:
daily_revenue = store.sales.groupby("Date")["Total Revenue"].sum()

plt.figure(figsize=(9, 5))
daily_revenue.plot(kind="line", marker="o")
plt.title("Daily Sales Revenue")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# Pie Chart:
sales_with_genre = pd.merge(
    store.sales,
    store.inventory[["Title", "Genre"]],
    on="Title",
    how="left"
)

genre_revenue = sales_with_genre.groupby("Genre")["Total Revenue"].sum()

plt.figure(figsize=(7, 7))
plt.pie(genre_revenue, labels=genre_revenue.index,
        autopct="%1.1f%%", startangle=90)
plt.title("Revenue by Genre")
plt.tight_layout()
plt.show()


# Heatmap:
plt.figure(figsize=(6, 4))
correlation = store.inventory[["Price", "Quantity"]].corr()
sns.heatmap(correlation, annot=True, cmap="Blues")
plt.title("Inventory Data Heatmap")
plt.tight_layout()
plt.show()


#  Save updated data 

store.inventory.to_csv("updated_inventory.csv", index=False)
store.sales.to_csv("updated_sales.csv", index=False)

print("\nProject completed successfully!")
print("Updated datasets saved as CSV files.")
