# SEE Optical Inventory Management System

## Project Description
The SEE Optical Inventory Management System is a Python application designed for a fictional eyewear business. It allows users to manage eyeglasses, sunglasses, and reading glasses inventory through a graphical user interface.

## Features
- Add new products.
- Remove existing products.
- Search for products by product ID.
- Update product prices and quantities.
- Identify products with low stock (5 or fewer items).
- Save inventory information using an SQLite database.
- Automatically load saved inventory when the application starts.

## Technologies Used
- Python 3
- Tkinter for the graphical user interface
- SQLite for database storage
- GitHub for source code management

## Project Files
- `product.py` - Defines the Product class.
- `inventory.py` - Manages inventory operations.
- `inventory_system.py` - Runs the main application and graphical interface.
- `database.py` - Creates and manages the SQLite database.
- `inventory.db` - Sample inventory database.

## Requirements
- Python 3 installed on your computer.
- Tkinter (normally included with standard Python installations).
- SQLite support (included with Python's sqlite3 module).

No additional Python packages are required.

## How to Run the Application

1. Download or clone this GitHub repository.
2. Open the project folder in Visual Studio Code or another Python editor.
3. Open a terminal in the project folder.
4. Run the following command:

```bash
python inventory_system.py
```

On some Windows computers, you may need to use:

```bash
py inventory_system.py
```

5. The SEE Optical Inventory window should open.

## How to Use the Application
- Enter product information in the input fields.
- Click Add Product to add an item.
- Select an item in the inventory table and click Remove Product to delete it.
- Enter a product ID and click Search Product to find an item.
- Select a product, enter a new price and quantity, and click Update Product.
- Click Check Low Stock to display products with five or fewer items remaining.

## Database Information
The application uses SQLite to store product information. The database is automatically created if it does not already exist. Product information is loaded when the application starts and saved when inventory changes are made.

## Author
SEE Optical Inventory Management System - Individual Final Project