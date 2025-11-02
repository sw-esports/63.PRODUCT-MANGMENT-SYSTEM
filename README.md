# 🏪 Product Management System

A complete product management system built with Python and SQLite for inventory tracking, sales recording, and stock management.

## 📋 Features

### Core Functionality
- ➕ **Add Products** - Add new products with name, category, price, quantity, and description
- 📋 **View All Products** - Display all products in a formatted table
- 🔍 **Search Products** - Search by product name or category
- ✏️ **Update Products** - Modify existing product details
- 🗑️ **Delete Products** - Remove products from inventory
- 💰 **Record Sales** - Track sales transactions and automatically update inventory
- 📊 **Sales Reports** - View comprehensive sales history with revenue calculations
- ⚠️ **Low Stock Alerts** - Get notifications for products below specified threshold

## 🗄️ Database Schema

### Products Table
- `id` - Unique product identifier (Primary Key)
- `name` - Product name
- `category` - Product category
- `price` - Product price
- `quantity` - Available stock quantity
- `description` - Product description
- `date_added` - Creation timestamp
- `last_updated` - Last modification timestamp

### Sales Table
- `id` - Unique sale identifier (Primary Key)
- `product_id` - Reference to product (Foreign Key)
- `quantity_sold` - Number of units sold
- `sale_price` - Total sale amount
- `sale_date` - Transaction timestamp

### Categories Table
- `id` - Unique category identifier (Primary Key)
- `name` - Category name (Unique)
- `description` - Category description

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher
- SQLite3 (included with Python)

### Installation

1. Clone or download this project
2. Navigate to the project directory:
```bash
cd "63.PRODUCT MANGMENT SYSTEM"
```

3. Run the application:
```bash
python main.py
```

## 💻 Usage

### Main Menu Options

1. **Add New Product**
   - Enter product details (name, category, price, quantity, description)
   - System validates input and stores in database

2. **View All Products**
   - Displays all products in formatted table
   - Shows total product count

3. **Search Product**
   - Search by name or category
   - Partial matching supported

4. **Update Product**
   - Select product by ID
   - Update any field (leave blank to keep current value)

5. **Delete Product**
   - Select product by ID
   - Requires confirmation before deletion

6. **Record Sale**
   - Enter product ID and quantity sold
   - Automatically updates inventory
   - Records transaction in sales table

7. **View Sales Report**
   - Shows all sales transactions
   - Displays total revenue

8. **Low Stock Alert**
   - Set custom threshold
   - Lists products below threshold
   - Color-coded alerts (Critical/Low)

9. **Exit**
   - Closes database connection
   - Exits application

## 📊 Example Usage

```python
# Adding a product
Name: Laptop
Category: Electronics
Price: $999.99
Quantity: 50
Description: High-performance laptop

# Recording a sale
Product ID: 1
Quantity Sold: 5
✓ Sale recorded! 5 units of 'Laptop' sold for $4999.95
  Remaining stock: 45
```

## 🔧 Technical Details

### Database
- **Type**: SQLite3
- **File**: `products.db` (created automatically)
- **Location**: Same directory as main.py

### Code Structure
- **Class**: `ProductManagementSystem`
- **Methods**: 
  - Database operations (CRUD)
  - Sales management
  - Reporting functions
  - Stock alerts

### Error Handling
- Input validation for all user inputs
- Database error handling with try-catch blocks
- User-friendly error messages

## 🛡️ Data Validation

- Price must be a positive number
- Quantity must be a positive integer
- Product ID must exist for updates/deletes
- Sufficient stock required for sales
- Unique constraints on category names

## 📈 Future Enhancements

Potential features to add:
- [ ] User authentication and authorization
- [ ] Multi-user support
- [ ] Export reports to CSV/PDF
- [ ] Product images
- [ ] Barcode scanning
- [ ] Supplier management
- [ ] Purchase order tracking
- [ ] Dashboard with analytics
- [ ] Email notifications for low stock
- [ ] RESTful API integration

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements.

## 📝 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

Created as part of the 100 Days of Projects challenge.

## 📞 Support

For issues or questions, please create an issue in the repository.

---

**Happy Managing! 🎉**
