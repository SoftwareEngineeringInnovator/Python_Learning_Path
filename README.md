# 🐍 Python Learning Path

Welcome to my Python Learning Path repository!

## 📖 About This Repository

This repository documents my journey learning Python through a five-week introductory programming course.

I use this space to organize my daily exercises, labs, homework assignments, coding practice, and learning notes.

My goal is to build a strong foundation in Python programming and gradually apply these skills to software engineering, IT automation, cybersecurity, and data analytics.

As I progress through the course, I practice writing Python scripts, working with data, automating tasks, troubleshooting errors, and maintaining my projects using Git and GitHub.

## 📚 Course Structure

| Week | Topics | Documentation |
|---|---|---|
| Week 1 | Python Fundamentals | Published |
| Week 2 | Functions, Dictionaries, Modules, Excel Automation, and Git | Published |
| Week 3 | Topics to be documented | In progress |
| Week 4 | Topics to be documented | Pending |
| Week 5 | Topics to be documented | Pending |

Each week is organized into daily folders containing exercises, practices, and learning notes.

## 🛠️ Tools and Technologies

- **Python 3** — Programming language
- **Visual Studio Code** — Code editor
- **Git Bash** — Command-line environment
- **Git and GitHub** — Version control and project management
- **Python Virtual Environments (`venv`)** — Isolated Python environments
- **openpyxl** — Reading, creating, and modifying Excel workbooks
- **Python Standard Library** — Modules such as `math` and `random`

## 📂 Repository Organization

The following structure summarizes the main folders and resources currently tracked in this repository.

```text
Python_Learning_Path/
│
├── Week_1/
│   ├── day_1/
│   ├── day_2/
│   ├── day_3/
│   ├── day_4/
│   └── resources.md
│
├── Week_2/
│   ├── day_1/
│   ├── day_2/
│   ├── day_3/
│   ├── day_4/
│   └── supplemental/
│       └── git_practice.py
│
├── spreadsheets/
│   ├── Friendly_Store_Inventory.xlsx
│   ├── Friendly_Store_Reorder.xlsx
│   ├── generating_random_names_exercise.xlsx
│   ├── inventory.xlsx
│   ├── my_first_excel.xlsx
│   ├── products.xlsx
│   ├── store_inventory.xlsx
│   ├── store_inventory_2.xlsx
│   └── student_tracker.xlsx
│
├── sample_folder/
│   └── sample.py
│
├── .gitignore
└── README.md
```

Individual daily folders contain Python exercises, practices, and notes. The `spreadsheets/` directory stores Excel workbooks used by the coursework.

Week 3 coursework is being developed separately and will be documented as it is completed.

## 🗓️ Weekly Learning Progress

### Week 1 — Python Fundamentals

Week 1 focuses on developing foundational Python programming skills.

The repository contains daily practice files, exercises, notes, and additional experiments organized across four days.

**Learning focus:**

- Writing and executing Python scripts
- Working with variables and basic data types
- Practicing Python syntax and control flow
- Developing problem-solving and debugging skills
- Organizing Python source files

### Week 2 — Functions, Dictionaries, Modules, and Excel Automation

Week 2 builds on Python fundamentals and introduces working with reusable functions, dictionaries, external modules, and spreadsheet automation.

**Learning activities include:**

- Creating and calling Python functions
- Passing parameters and returning values
- Using dictionaries to organize and retrieve information
- Iterating through lists, dictionaries, and Excel worksheet rows
- Creating and modifying Excel workbooks using `openpyxl`
- Reading product names, prices, and inventory quantities
- Checking stock levels and calculating inventory totals
- Calculating reorder amounts based on inventory thresholds
- Generating sample data and saving it to Excel
- Practicing Git commands and publishing completed coursework

**Selected completed exercises:**

| File | Description |
|---|---|
| `Week_2/day_3/exercise_1_W2D3.py` | Generates sample names and codes for an Excel workbook |
| `Week_2/day_4/practice_1_W2D4.py` | Opens an inventory workbook, reads its data, and adds an `order_amount` column |
| `Week_2/day_4/practice_2_W2D4.py` | Loads and reads Excel worksheets, retrieves cell values, and counts records |
| `Week_2/day_4/exercise_1_W2D4.py` | Uses functions and dictionaries to check inventory and calculate total stock |
| `Week_2/day_4/read_inventory.py` | Reads inventory data and builds a product-price dictionary |
| `Week_2/supplemental/git_practice.py` | Provides Git and GitHub practice |

### Weeks 3–5 — Continuing Development

Additional coursework will be documented as exercises are completed, tested, reviewed, and approved for publication.

## 📊 Excel Workbooks

The `spreadsheets/` directory contains supporting Excel files used by the Python exercises.

| Workbook | Purpose |
|---|---|
| `Friendly_Store_Inventory.xlsx` | Original store inventory data |
| `Friendly_Store_Reorder.xlsx` | Inventory workbook with calculated reorder amounts |
| `generating_random_names_exercise.xlsx` | Randomly generated names and codes |
| `inventory.xlsx` | Workbook used to practice adding and saving an Excel column |
| `my_first_excel.xlsx` | Introductory workbook used for reading worksheet data |
| `products.xlsx` | Product spreadsheet used in earlier coursework |
| `store_inventory.xlsx` | Product, price, and quantity data used in inventory exercises |
| `store_inventory_2.xlsx` | Additional store inventory workbook |
| `student_tracker.xlsx` | Student tracking workbook used in earlier coursework |

These workbooks support the Python exercises and provide sample data for practicing spreadsheet automation.

## ▶️ Running the Python Exercises

### 1. Clone the repository

```bash
git clone https://github.com/SoftwareEngineeringInnovator/Python_Learning_Path.git
```

### 2. Navigate into the project

```bash
cd Python_Learning_Path
```

### 3. Create a Python virtual environment

On Windows, using Git Bash:

```bash
python -m venv .venv
```

Activate the environment:

```bash
source .venv/Scripts/activate
```

### 4. Install the Excel library

For exercises that use Excel workbooks:

```bash
python -m pip install openpyxl
```

### 5. Run a Python exercise

For example:

```bash
python Week_2/day_4/exercise_1_W2D4.py
```

Run scripts from the repository root when they use relative file paths such as `spreadsheets/store_inventory.xlsx`.

Some exercises may require additional Python packages.

## 🎯 Learning Objectives

- Understand Python programming fundamentals.
- Develop problem-solving and debugging skills.
- Write readable, organized, and maintainable code.
- Practice functions, dictionaries, loops, and modules.
- Automate basic tasks using Python.
- Create, read, and modify Excel spreadsheets.
- Practice version control using Git and GitHub.
- Explore Python applications in cybersecurity, IT automation, and data analytics.

## 📈 Progress

This repository is updated as I complete and review new exercises, labs, and projects.

My approach is to learn through hands-on practice, test my code, troubleshoot errors, and commit completed work using Git.

## 👨‍💻 Author

**Fredy Chilito-Ramos**
**Software Engineering Innovator**
**US Army Veteran**

## 📌 Note

This repository is intended for educational purposes and documents my progress as a Python learner.

The examples, scripts, and supporting spreadsheets are part of my ongoing programming practice.