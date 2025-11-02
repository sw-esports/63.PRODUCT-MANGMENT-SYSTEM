# 🎓 Product Management System - CLI Version

Simple command-line interface for managing products using MySQL database.

## 📋 Prerequisites

1. **Python 3.x** installed
2. **MySQL Server** running
3. **mysql-connector-python** package

## 🚀 Installation

1. Install the required package:
```powershell
pip install mysql-connector-python
```

2. Update database credentials in `main.py` (lines 11-15):
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'password',  # Change this to your MySQL password
    'database': 'product_management'
}
```

## ▶️ How to Run

```powershell
python main.py
```

## 📖 Features

### 1️⃣ Show All Products
- Displays a formatted table of all products
- Shows ID, Name, Category, Price, Quantity, and Description

### 2️⃣ Add New Product
- Add a new product to the database
- Enter: Name, Category, Price, Quantity, Description

**Example:**
```
Product Name: Laptop
Category: Electronics
Price ($): 999.99
Quantity: 10
Description: High-performance laptop
```

### 3️⃣ Update Product
- Update existing product details
- Enter Product ID to update
- Press Enter to keep current values

**Example:**
```
Enter Product ID to update: 1
Name [Laptop]: Gaming Laptop
Category [Electronics]: (Press Enter to keep)
Price [999.99]: 1299.99
Quantity [10]: 15
```

### 4️⃣ Delete Product
- Delete a product by ID
- Requires confirmation (type 'yes' or 'y')

**Example:**
```
Enter Product ID to delete: 5
⚠️  Are you sure you want to delete 'Old Product'? (yes/no): yes
```

### 5️⃣ Search Product
- Search products by name (partial match)
- Case-insensitive search

**Example:**
```
Enter product name to search: laptop
```

### 6️⃣ Exit
- Exit the program

## 🎯 Menu Options

```
==================================================
🎓 PRODUCT MANAGEMENT SYSTEM - CLI VERSION
==================================================
1. Show All Products
2. Add New Product
3. Update Product
4. Delete Product
5. Search Product
6. Exit
==================================================
```

## 💡 Tips

- The program automatically creates the database and tables on first run
- All operations include error handling and validation
- Input validation for price and quantity (must be positive numbers)
- Confirmation required before deleting products

## 📝 Database Structure

**Table: products**
- `id` - Auto-increment primary key
- `name` - Product name
- `category` - Product category
- `price` - Product price (decimal)
- `quantity` - Stock quantity (integer)
- `description` - Product description
- `date_added` - When product was added
- `last_updated` - Last update timestamp

## ⚠️ Troubleshooting

**Database Connection Error:**
- Make sure MySQL server is running
- Check database credentials in `DB_CONFIG`
- Verify MySQL service is started

**Module Not Found:**
```powershell
pip install mysql-connector-python
```

**Permission Denied:**
- Run as administrator
- Check MySQL user permissions

## 👨‍🎓 School Project Notes

This is a simple, educational CLI application demonstrating:
- MySQL database operations
- CRUD operations (Create, Read, Update, Delete)
- Input validation
- Error handling
- User-friendly command-line interface

Perfect for learning database management with Python!

## 📞 Support

For issues or questions, check:
1. MySQL server status
2. Database credentials
3. Python and package installation
4. Error messages for specific guidance

---
Made with ❤️ for school project | Simple & Easy to Use
