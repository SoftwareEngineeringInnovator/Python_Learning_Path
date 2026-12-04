# ITP Week 2 Day 4 (In-Class) Practice 1
# 
# You will continue to work on the inventory spreadsheet that you created from yesterday's exercise
# $ ls -l spreadsheets/inventory.xlsx
# -rw-r--r-- 1 user 197--- --- Dec  3 09:42 spreadsheets/inventory.xlsx
# (.venv)

# import the appropriate method from the correct module
from openpyxl import load_workbook

# Import the workbook that you created in yesterday's exercise from
# "./spreadsheets/inventory.xlsx"
wb = load_workbook("./spreadsheets/inventory.xlsx")

# verify what sheet names are available
print("Available worksheet names:", wb.sheetnames)

# access and store the appropriate worksheet to the variable 'ws'
ws = wb["CURRENT_MONTH_INVENTORY"]

# Print out the cell values for each row
print("\nInventory worksheet data:")

for row in ws.values:
    print(row)
    
# Create a new column within that worksheet called order_amount
ws["F1"] = "order_amount"

print("\nNew column header:", ws["F1"].value)

# save the latest changes
wb.save("./spreadsheets/inventory.xlsx")

print("Inventory workbook saved successfully!")

# OPTION 1: Display only the Excel headers using Git Bash
# Run the following command directly in the terminal:
# python -c "from openpyxl import load_workbook; wb = load_workbook('spreadsheets/inventory.xlsx'); ws = wb['CURRENT_MONTH_INVENTORY']; print('Inventory headers:', list(ws.values)[0])"

# OPTION 2: Display only the Excel headers from this Python script
# Uncomment the following line, save the file, and run the script:
# print("Inventory headers:", list(ws.values)[0])