# ITP Week 2 Day 4 (In-Class) Practice 2
# Loading and Reading Excel Workbooks

# SCENARIO:
# Yesterday, you created "my_first_excel.xlsx".
# Today, we will open that same file and read its data.

# 1. Import load_workbook from openpyxl.
from openpyxl import load_workbook

# 2. Load "my_first_excel.xlsx" and store it in wb.
wb = load_workbook("spreadsheets/my_first_excel.xlsx")

# 3. Print all worksheet names using .sheetnames.
print("The worksheet name is:", wb.sheetnames)

# 4. Select the active worksheet and store it in ws.
ws = wb.active

# 5. Print the worksheet's title.
print("The worksheet title is:", ws.title)

# 6. Print the values stored in cells A2 and B2.
print("The value in cell A2 is:", ws["A2"].value)
print("The value in cell B2 is:", ws["B2"].value)

# 7. Print the total number of rows and columns.
print("The total number of rows is:", ws.max_row)
print("The total number of column is:", ws.max_column)

# 8. Use ws.values to loop through and print every row.
print("\nWorksheet data WITH headers:")
for row in ws.values:
    print(row)

# 9. Use iter_rows() to print the data without the header.
print("\nWorksheet data WITHOUT headers:")
for row in ws.iter_rows(min_row=2, values_only=True):
    print(row)

# 10. Count how many records exist, excluding the header.
total_records = ws.max_row - 1

print("\nTotal records excluding the header:", total_records)