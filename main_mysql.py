import mysql.connector
from datetime import datetime

# Database configuration for school project
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # Set your MySQL password here
    'database': 'product_management',
    'charset': 'utf8mb4'
}

class ProductManagementSystem:
    def __init__(self):
        self.create_database()
        self.create_tables()
    
    def get_connection(self):
        """Get MySQL database connection"""
        try:
            conn = mysql.connector.connect(**DB_CONFIG)
            return conn
        except mysql.connector.Error as e:
            print(f"✗ Database connection error: {e}")
            return None
    
    def create_database(self):
        """Create database if it doesn't exist"""
        try:
            # Connect without specifying database
            temp_config = DB_CONFIG.copy()
            temp_config.pop('database')
            conn = mysql.connector.connect(**temp_config)
            cursor = conn.cursor()
            
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
            conn.commit()
            cursor.close()
            conn.close()
            print("✓ Database created/verified successfully")
        except mysql.connector.Error as e:
            print(f"✗ Error creating database: {e}")
    
    def create_tables(self):
        """Create necessary tables if they don't exist"""
        conn = self.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        try:
            # Products table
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
            
            # Sales table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS sales (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    product_id INT NOT NULL,
                    quantity_sold INT NOT NULL,
                    sale_price DECIMAL(10, 2) NOT NULL,
                    sale_date DATETIME NOT NULL,
                    FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
                )
            ''')
            
            conn.commit()
            print("✓ Tables created successfully")
        except mysql.connector.Error as e:
            print(f"✗ Error creating tables: {e}")
        finally:
            cursor.close()
            conn.close()
    
    def add_product(self, name, category, price, quantity, description=""):
        """Add a new product to the database"""
        conn = self.get_connection()
        if not conn:
            return False
        
        cursor = conn.cursor()
        current_time = datetime.now()
        
        try:
            cursor.execute('''
                INSERT INTO products (name, category, price, quantity, description, date_added, last_updated)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            ''', (name, category, price, quantity, description, current_time, current_time))
            
            conn.commit()
            print(f"✓ Product '{name}' added successfully!")
            return True
        except mysql.connector.Error as e:
            print(f"✗ Error adding product: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def view_all_products(self):
        """Display all products"""
        conn = self.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM products ORDER BY id')
            products = cursor.fetchall()
            
            if not products:
                print("\n📦 No products found in the database.")
                return
            
            print("\n" + "="*120)
            print(f"{'ID':<5} {'Name':<20} {'Category':<15} {'Price':<10} {'Quantity':<10} {'Description':<30}")
            print("="*120)
            
            for product in products:
                print(f"{product[0]:<5} {product[1]:<20} {product[2]:<15} ${product[3]:<9.2f} {product[4]:<10} {product[5] or '':<30}")
            
            print("="*120)
            print(f"Total Products: {len(products)}\n")
            
        except mysql.connector.Error as e:
            print(f"✗ Error retrieving products: {e}")
        finally:
            cursor.close()
            conn.close()
    
    def search_product(self, search_term):
        """Search for products by name or category"""
        conn = self.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT * FROM products 
                WHERE name LIKE %s OR category LIKE %s
                ORDER BY id
            ''', (f'%{search_term}%', f'%{search_term}%'))
            
            products = cursor.fetchall()
            
            if not products:
                print(f"\n🔍 No products found matching '{search_term}'")
                return
            
            print(f"\n🔍 Search Results for '{search_term}':")
            print("="*120)
            print(f"{'ID':<5} {'Name':<20} {'Category':<15} {'Price':<10} {'Quantity':<10} {'Description':<30}")
            print("="*120)
            
            for product in products:
                print(f"{product[0]:<5} {product[1]:<20} {product[2]:<15} ${product[3]:<9.2f} {product[4]:<10} {product[5] or '':<30}")
            
            print("="*120 + "\n")
            
        except mysql.connector.Error as e:
            print(f"✗ Error searching products: {e}")
        finally:
            cursor.close()
            conn.close()
    
    def update_product(self, product_id, name=None, category=None, price=None, quantity=None, description=None):
        """Update product details"""
        conn = self.get_connection()
        if not conn:
            return False
        
        cursor = conn.cursor()
        
        try:
            # First check if product exists
            cursor.execute('SELECT * FROM products WHERE id = %s', (product_id,))
            product = cursor.fetchone()
            
            if not product:
                print(f"✗ Product with ID {product_id} not found!")
                return False
            
            # Build update query dynamically
            updates = []
            values = []
            
            if name is not None:
                updates.append("name = %s")
                values.append(name)
            if category is not None:
                updates.append("category = %s")
                values.append(category)
            if price is not None:
                updates.append("price = %s")
                values.append(price)
            if quantity is not None:
                updates.append("quantity = %s")
                values.append(quantity)
            if description is not None:
                updates.append("description = %s")
                values.append(description)
            
            if not updates:
                print("✗ No updates provided!")
                return False
            
            updates.append("last_updated = %s")
            values.append(datetime.now())
            values.append(product_id)
            
            query = f"UPDATE products SET {', '.join(updates)} WHERE id = %s"
            cursor.execute(query, values)
            conn.commit()
            
            print(f"✓ Product ID {product_id} updated successfully!")
            return True
            
        except mysql.connector.Error as e:
            print(f"✗ Error updating product: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def delete_product(self, product_id):
        """Delete a product from the database"""
        conn = self.get_connection()
        if not conn:
            return False
        
        cursor = conn.cursor()
        
        try:
            # Check if product exists
            cursor.execute('SELECT name FROM products WHERE id = %s', (product_id,))
            product = cursor.fetchone()
            
            if not product:
                print(f"✗ Product with ID {product_id} not found!")
                return False
            
            # Delete the product
            cursor.execute('DELETE FROM products WHERE id = %s', (product_id,))
            conn.commit()
            print(f"✓ Product '{product[0]}' (ID: {product_id}) deleted successfully!")
            return True
            
        except mysql.connector.Error as e:
            print(f"✗ Error deleting product: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def record_sale(self, product_id, quantity_sold):
        """Record a product sale"""
        conn = self.get_connection()
        if not conn:
            return False
        
        cursor = conn.cursor()
        
        try:
            # Check if product exists and has enough quantity
            cursor.execute('SELECT name, price, quantity FROM products WHERE id = %s', (product_id,))
            product = cursor.fetchone()
            
            if not product:
                print(f"✗ Product with ID {product_id} not found!")
                return False
            
            if product[2] < quantity_sold:
                print(f"✗ Insufficient stock! Available: {product[2]}, Requested: {quantity_sold}")
                return False
            
            # Record the sale
            sale_date = datetime.now()
            sale_price = float(product[1]) * quantity_sold
            
            cursor.execute('''
                INSERT INTO sales (product_id, quantity_sold, sale_price, sale_date)
                VALUES (%s, %s, %s, %s)
            ''', (product_id, quantity_sold, sale_price, sale_date))
            
            # Update product quantity
            new_quantity = product[2] - quantity_sold
            cursor.execute('UPDATE products SET quantity = %s, last_updated = %s WHERE id = %s',
                          (new_quantity, sale_date, product_id))
            
            conn.commit()
            print(f"✓ Sale recorded! {quantity_sold} units of '{product[0]}' sold for ${sale_price:.2f}")
            print(f"  Remaining stock: {new_quantity}")
            return True
            
        except mysql.connector.Error as e:
            print(f"✗ Error recording sale: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def view_sales_report(self):
        """Display sales report"""
        conn = self.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT s.id, p.name, s.quantity_sold, s.sale_price, s.sale_date
                FROM sales s
                JOIN products p ON s.product_id = p.id
                ORDER BY s.sale_date DESC
            ''')
            
            sales = cursor.fetchall()
            
            if not sales:
                print("\n📊 No sales recorded yet.")
                return
            
            print("\n" + "="*100)
            print(f"{'Sale ID':<10} {'Product':<25} {'Qty Sold':<12} {'Revenue':<15} {'Date':<20}")
            print("="*100)
            
            total_revenue = 0
            for sale in sales:
                print(f"{sale[0]:<10} {sale[1]:<25} {sale[2]:<12} ${float(sale[3]):<14.2f} {sale[4]:<20}")
                total_revenue += float(sale[3])
            
            print("="*100)
            print(f"Total Revenue: ${total_revenue:.2f}\n")
            
        except mysql.connector.Error as e:
            print(f"✗ Error retrieving sales report: {e}")
        finally:
            cursor.close()
            conn.close()
    
    def get_low_stock_alert(self, threshold=10):
        """Show products with low stock"""
        conn = self.get_connection()
        if not conn:
            return
        
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM products WHERE quantity <= %s ORDER BY quantity', (threshold,))
            products = cursor.fetchall()
            
            if not products:
                print(f"\n✓ All products have sufficient stock (above {threshold} units)")
                return
            
            print(f"\n⚠️  LOW STOCK ALERT (Threshold: {threshold} units)")
            print("="*100)
            print(f"{'ID':<5} {'Name':<25} {'Category':<15} {'Quantity':<10} {'Status':<15}")
            print("="*100)
            
            for product in products:
                status = "🔴 CRITICAL" if product[4] <= 5 else "🟡 LOW"
                print(f"{product[0]:<5} {product[1]:<25} {product[2]:<15} {product[4]:<10} {status:<15}")
            
            print("="*100 + "\n")
            
        except mysql.connector.Error as e:
            print(f"✗ Error checking stock: {e}")
        finally:
            cursor.close()
            conn.close()


def display_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("    🏫 SCHOOL PROJECT: PRODUCT MANAGEMENT SYSTEM 🏫")
    print("="*60)
    print("1.  ➕ Add New Product")
    print("2.  📋 View All Products")
    print("3.  🔍 Search Product")
    print("4.  ✏️  Update Product")
    print("5.  🗑️  Delete Product")
    print("6.  💰 Record Sale")
    print("7.  📊 View Sales Report")
    print("8.  ⚠️  Low Stock Alert")
    print("9.  🚪 Exit")
    print("="*60)


def main():
    """Main application loop"""
    print("🏫 Welcome to School Project: Product Management System")
    print("📚 Using MySQL Database for data storage")
    print("⚠️  Make sure MySQL server is running and accessible")
    
    try:
        pms = ProductManagementSystem()
    except Exception as e:
        print(f"❌ Failed to initialize system: {e}")
        print("💡 Make sure MySQL is running and check your database configuration")
        return
    
    while True:
        display_menu()
        choice = input("\n👉 Enter your choice (1-9): ").strip()
        
        if choice == '1':
            print("\n➕ ADD NEW PRODUCT")
            print("-" * 40)
            name = input("Product Name: ").strip()
            category = input("Category: ").strip()
            try:
                price = float(input("Price: $"))
                quantity = int(input("Quantity: "))
                description = input("Description (optional): ").strip()
                pms.add_product(name, category, price, quantity, description)
            except ValueError:
                print("✗ Invalid input! Price must be a number and quantity must be an integer.")
        
        elif choice == '2':
            pms.view_all_products()
        
        elif choice == '3':
            search_term = input("\n🔍 Enter search term (name or category): ").strip()
            pms.search_product(search_term)
        
        elif choice == '4':
            print("\n✏️  UPDATE PRODUCT")
            print("-" * 40)
            try:
                product_id = int(input("Enter Product ID to update: "))
                print("\nLeave blank to keep current value:")
                name = input("New Name: ").strip() or None
                category = input("New Category: ").strip() or None
                price_input = input("New Price: $").strip()
                price = float(price_input) if price_input else None
                quantity_input = input("New Quantity: ").strip()
                quantity = int(quantity_input) if quantity_input else None
                description = input("New Description: ").strip() or None
                
                pms.update_product(product_id, name, category, price, quantity, description)
            except ValueError:
                print("✗ Invalid input!")
        
        elif choice == '5':
            try:
                product_id = int(input("\n🗑️  Enter Product ID to delete: "))
                confirm = input(f"⚠️  Are you sure you want to delete product ID {product_id}? (yes/no): ").strip().lower()
                if confirm == 'yes':
                    pms.delete_product(product_id)
                else:
                    print("❌ Deletion cancelled.")
            except ValueError:
                print("✗ Invalid Product ID!")
        
        elif choice == '6':
            print("\n💰 RECORD SALE")
            print("-" * 40)
            try:
                product_id = int(input("Enter Product ID: "))
                quantity_sold = int(input("Quantity Sold: "))
                pms.record_sale(product_id, quantity_sold)
            except ValueError:
                print("✗ Invalid input!")
        
        elif choice == '7':
            pms.view_sales_report()
        
        elif choice == '8':
            try:
                threshold = input("\n⚠️  Enter stock threshold (default 10): ").strip()
                threshold = int(threshold) if threshold else 10
                pms.get_low_stock_alert(threshold)
            except ValueError:
                print("✗ Invalid threshold! Using default (10)")
                pms.get_low_stock_alert(10)
        
        elif choice == '9':
            print("\n🎓 Thank you for using the School Project: Product Management System!")
            print("📚 Hope this helps with your studies!")
            break
        
        else:
            print("\n✗ Invalid choice! Please select 1-9.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()