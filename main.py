"""
Simple CLI Product Management System for School Project
Using MySQL Database
"""

import mysql.connector
from datetime import datetime
import sys

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'password',  # Change this to your MySQL password
    'database': 'product_management'
}

def get_connection():
    """Connect to MySQL database"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as e:
        print(f"Database connection error: {e}")
        print(" Make sure MySQL is running and credentials are correct!")
        return None

def create_database():
    """Create database and tables if they don't exist"""
    try:
        # Connect without database
        temp_config = DB_CONFIG.copy()
        temp_config.pop('database')
        conn = mysql.connector.connect(**temp_config)
        cursor = conn.cursor()
        
        # Create database
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        conn.commit()
        cursor.close()
        conn.close()
        
        # Now connect to the database and create tables
        conn = get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        # Create products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                category VARCHAR(100) NOT NULL,
                price DECIMAL(10, 2) NOT NULL,
                quantity INT NOT NULL,
                description TEXT,
                date_added DATETIME NOT NULL,
                last_updated DATETIME NOT NULL
            )
        ''')
        
        conn.commit()
        cursor.close()
        conn.close()
        print("✅ Database setup complete!\n")
        
    except mysql.connector.Error as e:
        print(f"❌ Error setting up database: {e}")

def show_all_products():
    """Display all products"""
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT * FROM products ORDER BY id')
        products = cursor.fetchall()
        
        if not products:
            print("\n📦 No products found in database.\n")
            return
        
        print("\n" + "="*100)
        print("📦 ALL PRODUCTS")
        print("="*100)
        print(f"{'ID':<5} {'Name':<25} {'Category':<15} {'Price':<10} {'Qty':<8} {'Description':<30}")
        print("-"*100)
        
        for product in products:
            product_id = product[0]
            name = product[1][:24]
            category = product[2][:14]
            price = f"${product[3]:.2f}"
            quantity = product[4]
            description = product[5][:29] if product[5] else ""
            
            print(f"{product_id:<5} {name:<25} {category:<15} {price:<10} {quantity:<8} {description:<30}")
        
        print("="*100 + "\n")
        
    except mysql.connector.Error as e:
        print(f"❌ Error fetching products: {e}")
    finally:
        cursor.close()
        conn.close()

def add_product():
    """Add a new product"""
    print("\n➕ ADD NEW PRODUCT")
    print("-"*50)
    
    try:
        name = input("Product Name: ").strip()
        if not name:
            print("❌ Product name cannot be empty!")
            return
        
        category = input("Category: ").strip()
        if not category:
            print("❌ Category cannot be empty!")
            return
        
        price = float(input("Price ($): "))
        if price < 0:
            print("❌ Price cannot be negative!")
            return
        
        quantity = int(input("Quantity: "))
        if quantity < 0:
            print("❌ Quantity cannot be negative!")
            return
        
        description = input("Description (optional): ").strip()
        
        # Add to database
        conn = get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        current_time = datetime.now()
        
        cursor.execute('''
            INSERT INTO products (name, category, price, quantity, description, date_added, last_updated)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        ''', (name, category, price, quantity, description, current_time, current_time))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"\n✅ Product '{name}' added successfully!\n")
        
    except ValueError:
        print("❌ Invalid input! Please enter valid numbers for price and quantity.")
    except mysql.connector.Error as e:
        print(f"❌ Error adding product: {e}")

def update_product():
    """Update an existing product"""
    print("\n✏️  UPDATE PRODUCT")
    print("-"*50)
    
    try:
        product_id = int(input("Enter Product ID to update: "))
        
        # Check if product exists
        conn = get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE id = %s', (product_id,))
        product = cursor.fetchone()
        
        if not product:
            print(f"❌ Product with ID {product_id} not found!")
            cursor.close()
            conn.close()
            return
        
        # Show current values
        print(f"\nCurrent values for Product ID {product_id}:")
        print(f"Name: {product[1]}")
        print(f"Category: {product[2]}")
        print(f"Price: ${product[3]:.2f}")
        print(f"Quantity: {product[4]}")
        print(f"Description: {product[5]}")
        print("\nEnter new values (press Enter to keep current value):")
        
        # Get new values
        name = input(f"Name [{product[1]}]: ").strip() or product[1]
        category = input(f"Category [{product[2]}]: ").strip() or product[2]
        
        price_input = input(f"Price [{product[3]}]: ").strip()
        price = float(price_input) if price_input else product[3]
        
        qty_input = input(f"Quantity [{product[4]}]: ").strip()
        quantity = int(qty_input) if qty_input else product[4]
        
        description = input(f"Description [{product[5]}]: ").strip() or product[5]
        
        # Update database
        current_time = datetime.now()
        cursor.execute('''
            UPDATE products 
            SET name=%s, category=%s, price=%s, quantity=%s, description=%s, last_updated=%s 
            WHERE id=%s
        ''', (name, category, price, quantity, description, current_time, product_id))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"\n✅ Product ID {product_id} updated successfully!\n")
        
    except ValueError:
        print("❌ Invalid input! Please enter valid numbers.")
    except mysql.connector.Error as e:
        print(f"❌ Error updating product: {e}")

def delete_product():
    """Delete a product"""
    print("\n🗑️  DELETE PRODUCT")
    print("-"*50)
    
    try:
        product_id = int(input("Enter Product ID to delete: "))
        
        # Check if product exists
        conn = get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        cursor.execute('SELECT name FROM products WHERE id = %s', (product_id,))
        product = cursor.fetchone()
        
        if not product:
            print(f"❌ Product with ID {product_id} not found!")
            cursor.close()
            conn.close()
            return
        
        # Confirm deletion
        confirm = input(f"\n⚠️  Are you sure you want to delete '{product[0]}'? (yes/no): ").strip().lower()
        
        if confirm == 'yes' or confirm == 'y':
            cursor.execute('DELETE FROM products WHERE id = %s', (product_id,))
            conn.commit()
            print(f"\n✅ Product '{product[0]}' deleted successfully!\n")
        else:
            print("\n❌ Deletion cancelled.\n")
        
        cursor.close()
        conn.close()
        
    except ValueError:
        print("❌ Invalid input! Please enter a valid product ID.")
    except mysql.connector.Error as e:
        print(f"❌ Error deleting product: {e}")

def search_product():
    """Search products by name"""
    print("\n🔍 SEARCH PRODUCT")
    print("-"*50)
    
    search_term = input("Enter product name to search: ").strip()
    
    if not search_term:
        print("❌ Search term cannot be empty!")
        return
    
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT * FROM products WHERE name LIKE %s ORDER BY id', (f'%{search_term}%',))
        products = cursor.fetchall()
        
        if not products:
            print(f"\n📦 No products found matching '{search_term}'.\n")
            return
        
        print("\n" + "="*100)
        print(f"🔍 SEARCH RESULTS FOR: {search_term}")
        print("="*100)
        print(f"{'ID':<5} {'Name':<25} {'Category':<15} {'Price':<10} {'Qty':<8} {'Description':<30}")
        print("-"*100)
        
        for product in products:
            product_id = product[0]
            name = product[1][:24]
            category = product[2][:14]
            price = f"${product[3]:.2f}"
            quantity = product[4]
            description = product[5][:29] if product[5] else ""
            
            print(f"{product_id:<5} {name:<25} {category:<15} {price:<10} {quantity:<8} {description:<30}")
        
        print("="*100 + "\n")
        
    except mysql.connector.Error as e:
        print(f"❌ Error searching products: {e}")
    finally:
        cursor.close()
        conn.close()

def show_menu():
    """Display main menu"""
    print("\n" + "="*50)
    print("🎓 PRODUCT MANAGEMENT SYSTEM - CLI VERSION")
    print("="*50)
    print("1. Show All Products")
    print("2. Add New Product")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Search Product")
    print("6. Exit")
    print("="*50)

def main():
    """Main program loop"""
    print("\n🎓 Welcome to Product Management System!")
    print("📚 Simple CLI Version for School Project\n")
    
    # Setup database
    create_database()
    
    while True:
        show_menu()
        
        try:
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '1':
                show_all_products()
            elif choice == '2':
                add_product()
            elif choice == '3':
                update_product()
            elif choice == '4':
                delete_product()
            elif choice == '5':
                search_product()
            elif choice == '6':
                print("\n👋 Thank you for using Product Management System!")
                print("📚 Have a great day!\n")
                sys.exit(0)
            else:
                print("\n❌ Invalid choice! Please enter a number between 1-6.\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Program interrupted. Goodbye!\n")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}\n")

if __name__ == "__main__":
    main()
