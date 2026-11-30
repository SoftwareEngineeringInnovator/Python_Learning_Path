# ITP Week 2 Day 3 Exercise
# Modules, Dictionaries, Functions, and Excel Automation

# SCENARIO:
# You are creating an Excel report for a small store.
# The store wants to track products, prices, and inventory.


# 1. Import the random module and Workbook from openpyxl.
import random
from openpyxl import Workbook

# 2. Create a workbook and rename the active
# worksheet to "Store Inventory".
wb = Workbook()
ws = wb.active
ws.title = "Store Inventory"
print("Worksheet name:", ws.title)

# 3. Add these headers using ws.append():
# Product, Price, Quantity
ws.append(["Product", "Price", "Quantity"])
print("Headers:", ws["A1"].value, ws["B1"].value, ws["C1"].value)

# 4. Use the following list of dictionaries:

products = [
    {"name": "Apples", "price": 2.756},
    {"name": "Bananas", "price": 1.894},
    {"name": "Oranges", "price": 3.459},
    {"name": "Grapes", "price": 4.125}
]

print("Total products:", len(products))
print("First product:", products[0]["name"])
print("First product price:", products[0]["price"])

# 5. Create a function named add_product(product).
def add_product(product):

# a. Get the name and price from the dictionary.
    name = product["name"]
    price = product["price"]

# b. Round the price to 2 decimal places.
    price = round(price, 2)

# c. Generate a random quantity between 5 and 50.
    quantity = random.randint(5, 50)
    print("Product:", name)
    print("Price:", price)
    print("Quantity", quantity)

# d. Use ws.append() to add the information to Excel.
    ws.append([name, price, quantity])

# 6. Loop through products and call add_product()
# for each dictionary.
for product in products:
    add_product(product)

# 7. Use ws.iter_rows(values_only=True) to
# print the worksheet data.
for row in ws.iter_rows(values_only=True):
    print(row)
# 8. Create a second worksheet named "Summary".
# Add "Total Products" to A1 and use len()
# to add the number of products to B1.
summary_ws = wb.create_sheet("Summary")
summary_ws["A1"] = "Total Products"
summary_ws["B1"] = len(products)

print("Summary worksheet:", summary_ws.title)
print("Total Products:", summary_ws["B1"].value)

# 9. Save the workbook as "store_inventory.xlsx".
wb.save("spreadsheets/store_inventory_2.xlsx")
# BONUS:
# Use random.choice() to select a random product
# and print its name.
random_product = random.choice(products)
print("Random product:", random_product["name"])