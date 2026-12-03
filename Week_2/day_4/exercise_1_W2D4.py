# ITP Week 2 Day 4 Exercise
# Modules, Functions, Dictionaries, and Excel Automation

# SCENARIO:
# You are continuing the store inventory project from Day 3.
# Create functions to read and analyze the Excel data.

# 1. Import load_workbook from openpyxl.
from openpyxl import load_workbook

# Bonus: Import the math module
import math

# 2. Load "store_inventory.xlsx"
wb = load_workbook("spreadsheets/store_inventory.xlsx")

# a. Then select "Store Inventory" worksheet.
ws = wb["Store Inventory"]

# 3. Create a function named get_inventory that:
def get_inventory(ws):
# a. Accepts a worksheet as a parameter.
    inventory = {}

    # b. Loops through the rows, skipping the header.
    for row in ws.iter_rows(min_row=2, values_only=True):

        # c. Creates a dictionary where each product name is the key and its quantity is the value.
        product_name = row[0]
        quantity = row[2]

        inventory[product_name] = quantity

    # d. Returns the dictionary.
    return inventory
    
# 4. Call get_inventory() and store the returned dictionary in a variable named inventory.
inventory = get_inventory(ws)

print("Store Inventory:", inventory)

# 5. Create a function named check_stock that:

# a. Accepts the inventory dictionary as a parameter.
def check_stock(inventory):

    # b. Loops through the dictionary using .items().
    for product, quantity in inventory.items():

        # c. Prints "Low Stock" if quantity is below 20.
        if quantity < 20:
            print(product, "- Low Stock")

        # d. Otherwise, prints "In Stock".
        else:
            print(product, "- In Stock")

# 6. Call check_stock() using your inventory dictionary.
check_stock(inventory)

# 7. Create a function named total_stock that:

# a. Accepts the inventory dictionary as a parameter.
def total_stock(inventory):

    # b. Uses a loop to add all product quantities.
    total = 0

    for product, quantity in inventory.items():
        total = total + quantity

    # c. Returns the total quantity.
    return total

# 8. Call total_stock(), store the returned value,
total_items = total_stock(inventory)

# and print the total number of items in stock.
print("Total number of items in stock:", total_items)

# BONUS:
# Import the math module.
# Create a function that accepts the total stock
# and returns the number rounded up to the nearest 10.
# Hint: Use math.ceil().

def round_stock(total_stock):
    rounded_total = math.ceil(total_stock / 10) * 10
    return rounded_total

# Call the bonus function and display the rounded stock.
rounded_stock = round_stock(total_items)

print("Total stock rounded up to the nearest 10:", rounded_stock)