# 📦 Inventory List Analyzer

## 📌 Project Overview
**Inventory List Analyzer** is a simple Python-based program designed to manage and analyze inventory items. It allows users to enter item names, categories, and quantities, then generates a detailed inventory summary with useful stock statistics.

This project demonstrates the use of Python lists, loops, built-in functions, user input, and basic data analysis.

## 🎯 Objectives
- Collect inventory details from users.
- Store item names and quantities in lists.
- Calculate total inventory quantity.
- Find average stock quantity per item.
- Identify the most and least stocked items.
- Display an inventory summary with explanations.

## ✨ Features

### 1. Inventory Data Collection
- Enter item name.
- Enter item category.
- Enter item quantity.
- Add multiple items using a loop.

### 2. Inventory Summary
- Display total different items.
- Display all item names.
- Calculate total quantity in stock.
- Calculate average quantity per item.

### 3. Stock Analysis
- Identify the most stocked item.
- Identify the least stocked item.
- Display stock quantities with item names.

### 4. Sorting
- Display item names in reverse alphabetical order.

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Platform:** OnlineGDB / Python IDLE / VS Code

## 🧠 Python Concepts Used
- `print()` – Display output.
- `input()` – Collect user input.
- `int()` – Convert quantity into an integer.
- `list` – Store item names and quantities.
- `append()` – Add new inventory records.
- `while` loop – Repeat item collection.
- `if` statement – Control program termination.
- `len()` – Count different items.
- `sum()` – Calculate total quantity.
- `max()` – Find the highest quantity.
- `min()` – Find the lowest quantity.
- `index()` – Find the position of a quantity.
- `sorted()` – Sort item names.
- `join()` – Display list elements as text.
- `map()` – Convert quantities into strings.
- `f-string` – Format output messages.

## ▶️ How to Run the Project

1. Download or copy the Python source code.
2. Open it in Python IDLE, VS Code, or OnlineGDB.
3. Run the program.
4. Enter the item name, category, and quantity.
5. Choose `y` to add another item or `n` to finish.
6. View the generated Inventory Summary.

## 💻 Sample Output

```text
Welcome to Inventory List Analyzer !

Enter item name: Rice
Enter category: Grocery
Enter quantity: 50

Do you want to add more items (y/n): y

Enter item name: Sugar
Enter category: Grocery
Enter quantity: 30

Do you want to add more items (y/n): y

Enter item name: Oil
Enter category: Grocery
Enter quantity: 20

Do you want to add more items (y/n): n

========== INVENTORY SUMMARY ==========

Total Different Items: 3
Item Names Like : Rice, Sugar, Oil

Total Quantity in Stock: 100

Average quantity per Item : 33.33

Most Stocked Item : Rice (50 units)

Least Stocked Item : Oil (20 units)

Item Sorted By Quantity (Hight To Low )
Sorted Item : ['Sugar', 'Rice', 'Oil']
```

## 📈 Example Calculation

**Total Quantity in Stock**

50 + 30 + 20 = 100

**Average Quantity per Item**

100 / 3 = 33.33

**Most Stocked Item**

Rice – 50 units

**Least Stocked Item**

Oil – 20 units

## 🚀 Future Improvements
- Store item categories in a separate list.
- Sort items by actual quantity from highest to lowest.
- Add low-stock alerts.
- Prevent negative quantities.
- Add search functionality.
- Save inventory data to a file.
- Build a graphical user interface.

## 👨‍💻 Author
**Meet Oza**

Python Programming Student

## 📄 License
This project is created for educational and practical examination purposes.

**#Screenshots Of Code** 
<img width="1468" height="865" alt="image" src="https://github.com/user-attachments/assets/6a85d781-dea3-41a7-a00d-75b75539c58b" />
<img width="1448" height="761" alt="image" src="https://github.com/user-attachments/assets/f0af1e00-4b4a-415b-889e-97a6add6c0d5" />
