from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
import mysql.connector
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'school-project-secret-key'

# Initialize cart in session
def get_cart():
    if 'cart' not in session:
        session['cart'] = []
    return session['cart']

# Database configuration for school project
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'password',  # Set your MySQL password here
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
            print(f"Database connection error: {e}")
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
            print(f"Error creating database: {e}")
    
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
                    customer_name VARCHAR(255) DEFAULT '',
                    FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
                )
            ''')
            
            conn.commit()
            print("✓ Tables created successfully")
            
            # Add sample data if tables are empty
            self.add_sample_data(cursor, conn)
            
        except mysql.connector.Error as e:
            print(f"Error creating tables: {e}")
        finally:
            cursor.close()
            conn.close()
    
    def add_sample_data(self, cursor, conn):
        """Add sample data if database is empty"""
        try:
            # Check if products table is empty
            cursor.execute('SELECT COUNT(*) FROM products')
            count = cursor.fetchone()[0]
            
            if count == 0:
                # Add sample products
                sample_products = [
                    ('Laptop Pro', 'Electronics', 1299.99, 25, 'High-performance laptop for professionals'),
                    ('Wireless Mouse', 'Electronics', 29.99, 100, 'Ergonomic wireless mouse with long battery life'),
                    ('Coffee Mug', 'Home & Garden', 12.99, 50, 'Ceramic coffee mug with heat retention'),
                    ('Programming Book', 'Books', 49.99, 30, 'Complete guide to modern programming'),
                    ('Running Shoes', 'Sports', 89.99, 40, 'Comfortable running shoes for all terrains'),
                    ('Smartphone', 'Electronics', 799.99, 15, 'Latest smartphone with advanced features'),
                    ('Desk Lamp', 'Home & Garden', 24.99, 60, 'LED desk lamp with adjustable brightness'),
                    ('Water Bottle', 'Sports', 19.99, 80, 'Insulated water bottle for sports activities')
                ]
                
                current_time = datetime.now()
                for product in sample_products:
                    cursor.execute('''
                        INSERT INTO products (name, category, price, quantity, description, date_added, last_updated)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                    ''', (*product, current_time, current_time))
                
                conn.commit()
                print("✓ Sample products added successfully")
                
                # Add some sample sales
                sample_sales = [
                    (1, 2, 2599.98, '2025-10-15 10:30:00', 'John Smith'),
                    (2, 5, 149.95, '2025-10-15 14:20:00', 'Sarah Johnson'),
                    (3, 3, 38.97, '2025-10-16 09:15:00', 'Mike Wilson'),
                    (4, 1, 49.99, '2025-10-16 16:45:00', 'Emily Davis'),
                    (5, 2, 179.98, '2025-10-17 11:30:00', 'Chris Brown'),
                    (1, 1, 1299.99, '2025-10-18 13:20:00', 'Lisa Anderson'),
                    (6, 1, 799.99, '2025-10-19 15:10:00', 'David Miller'),
                    (7, 3, 74.97, '2025-10-19 17:30:00', 'Jessica Taylor')
                ]
                
                for sale in sample_sales:
                    cursor.execute('''
                        INSERT INTO sales (product_id, quantity_sold, sale_price, sale_date, customer_name)
                        VALUES (%s, %s, %s, %s, %s)
                    ''', sale)
                    
                    # Update product quantities
                    cursor.execute('''
                        UPDATE products SET quantity = quantity - %s WHERE id = %s
                    ''', (sale[1], sale[0]))
                
                conn.commit()
                print("✓ Sample sales data added successfully")
                
        except mysql.connector.Error as e:
            print(f"Note: Could not add sample data: {e}")
    
    def get_all_products(self):
        """Get all products"""
        conn = self.get_connection()
        if not conn:
            return []
        
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM products ORDER BY id')
            products = cursor.fetchall()
            return products
        except mysql.connector.Error as e:
            print(f"Error fetching products: {e}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def add_product(self, name, category, price, quantity, description=""):
        """Add a new product"""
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
            return True
        except mysql.connector.Error as e:
            print(f"Error adding product: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def update_product(self, product_id, name, category, price, quantity, description):
        """Update product details"""
        conn = self.get_connection()
        if not conn:
            return False
        
        cursor = conn.cursor()
        current_time = datetime.now()
        
        try:
            cursor.execute('''
                UPDATE products SET name=%s, category=%s, price=%s, quantity=%s, 
                description=%s, last_updated=%s WHERE id=%s
            ''', (name, category, price, quantity, description, current_time, product_id))
            
            conn.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Error updating product: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def delete_product(self, product_id):
        """Delete a product"""
        conn = self.get_connection()
        if not conn:
            return False
        
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM products WHERE id=%s', (product_id,))
            conn.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Error deleting product: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def get_sales_data(self):
        """Get comprehensive sales data"""
        conn = self.get_connection()
        if not conn:
            return {}
        
        cursor = conn.cursor(dictionary=True)
        
        try:
            # Total sales
            cursor.execute('SELECT SUM(sale_price) as total_revenue, COUNT(*) as total_orders FROM sales')
            sales_summary = cursor.fetchone()
            
            # Monthly sales
            cursor.execute('''
                SELECT DATE_FORMAT(sale_date, '%Y-%m') as month, 
                       SUM(sale_price) as revenue, 
                       COUNT(*) as orders
                FROM sales 
                GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
                ORDER BY month DESC
                LIMIT 12
            ''')
            monthly_sales = cursor.fetchall()
            
            # Top selling products
            cursor.execute('''
                SELECT p.name, p.category, SUM(s.quantity_sold) as total_sold, 
                       SUM(s.sale_price) as revenue
                FROM sales s
                JOIN products p ON s.product_id = p.id
                GROUP BY p.id, p.name, p.category
                ORDER BY total_sold DESC
                LIMIT 10
            ''')
            top_products = cursor.fetchall()
            
            # Recent orders
            cursor.execute('''
                SELECT s.id, p.name, s.quantity_sold, s.sale_price, s.sale_date
                FROM sales s
                JOIN products p ON s.product_id = p.id
                ORDER BY s.sale_date DESC
                LIMIT 20
            ''')
            recent_orders = cursor.fetchall()
            
            return {
                'total_revenue': sales_summary['total_revenue'] or 0,
                'total_orders': sales_summary['total_orders'] or 0,
                'monthly_sales': monthly_sales,
                'top_products': top_products,
                'recent_orders': recent_orders
            }
        except mysql.connector.Error as e:
            print(f"Error getting sales data: {e}")
            return {}
        finally:
            cursor.close()
            conn.close()
    
    def get_inventory_stats(self):
        """Get inventory statistics"""
        conn = self.get_connection()
        if not conn:
            return {}
        
        cursor = conn.cursor(dictionary=True)
        
        try:
            # Basic stats
            cursor.execute('''
                SELECT COUNT(*) as total_products,
                       SUM(quantity) as total_stock,
                       SUM(price * quantity) as inventory_value,
                       AVG(price) as avg_price
                FROM products
            ''')
            stats = cursor.fetchone()
            
            # Low stock products
            cursor.execute('''
                SELECT id, name, category, quantity 
                FROM products 
                WHERE quantity <= 10 
                ORDER BY quantity ASC
            ''')
            low_stock = cursor.fetchall()
            
            # Category breakdown
            cursor.execute('''
                SELECT category, COUNT(*) as product_count, SUM(quantity) as total_qty
                FROM products
                GROUP BY category
                ORDER BY product_count DESC
            ''')
            categories = cursor.fetchall()
            
            return {
                'total_products': stats['total_products'] or 0,
                'total_stock': stats['total_stock'] or 0,
                'inventory_value': stats['inventory_value'] or 0,
                'avg_price': stats['avg_price'] or 0,
                'low_stock': low_stock,
                'categories': categories
            }
        except mysql.connector.Error as e:
            print(f"Error getting inventory stats: {e}")
            return {}
        finally:
            cursor.close()
            conn.close()
    
    def record_sale(self, product_id, quantity_sold, customer_name=""):
        """Record a sale transaction"""
        conn = self.get_connection()
        if not conn:
            return False
        
        cursor = conn.cursor()
        
        try:
            # Get product details
            cursor.execute('SELECT price, quantity FROM products WHERE id=%s', (product_id,))
            product = cursor.fetchone()
            
            if not product or product[1] < quantity_sold:
                return False
            
            # Record sale
            sale_price = product[0] * quantity_sold
            cursor.execute('''
                INSERT INTO sales (product_id, quantity_sold, sale_price, sale_date, customer_name)
                VALUES (%s, %s, %s, %s, %s)
            ''', (product_id, quantity_sold, sale_price, datetime.now(), customer_name))
            
            # Update product quantity
            new_quantity = product[1] - quantity_sold
            cursor.execute('UPDATE products SET quantity=%s WHERE id=%s', (new_quantity, product_id))
            
            conn.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Error recording sale: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

# Initialize the PMS
pms = ProductManagementSystem()

@app.route('/')
def index():
    """Main dashboard"""
    products = pms.get_all_products()
    return render_template('index.html', products=products)

@app.route('/add_product', methods=['GET', 'POST'])
def add_product():
    """Add new product"""
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        price = float(request.form['price'])
        quantity = int(request.form['quantity'])
        description = request.form['description']
        
        if pms.add_product(name, category, price, quantity, description):
            flash('Product added successfully!', 'success')
        else:
            flash('Error adding product!', 'error')
        
        return redirect(url_for('index'))
    
    return render_template('add_product.html')

# Admin Routes
@app.route('/admin')
def admin_dashboard():
    """Admin dashboard with analytics"""
    sales_data = pms.get_sales_data()
    inventory_stats = pms.get_inventory_stats()
    products = pms.get_all_products()
    
    # Create analytics object for dashboard
    analytics = {
        'total_revenue': sales_data.get('total_revenue', 0),
        'total_orders': sales_data.get('total_orders', 0),
        'total_products': len(products),
        'low_stock_count': len([p for p in products if p['quantity'] <= 10]),
        'monthly_sales': sales_data.get('monthly_sales', []),
        'top_products': sales_data.get('top_products', []),
        'recent_sales': sales_data.get('recent_orders', []),
        'category_distribution': inventory_stats.get('categories', [])
    }
    
    return render_template('admin/dashboard.html', 
                         analytics=analytics,
                         sales_data=sales_data, 
                         inventory_stats=inventory_stats,
                         products=products)

@app.route('/admin/products')
def admin_products():
    """Admin product management"""
    products = pms.get_all_products()
    return render_template('admin/products.html', products=products)

@app.route('/admin/product/edit/<int:product_id>', methods=['GET', 'POST'])
def admin_edit_product(product_id):
    """Edit product"""
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        price = float(request.form['price'])
        quantity = int(request.form['quantity'])
        description = request.form['description']
        
        if pms.update_product(product_id, name, category, price, quantity, description):
            flash('Product updated successfully!', 'success')
        else:
            flash('Error updating product!', 'error')
        
        return redirect(url_for('admin_products'))
    
    # Get product data for editing
    products = pms.get_all_products()
    product = next((p for p in products if p['id'] == product_id), None)
    
    if not product:
        flash('Product not found!', 'error')
        return redirect(url_for('admin_products'))
    
    return render_template('admin/edit_product.html', product=product)

@app.route('/admin/product/delete/<int:product_id>', methods=['POST'])
def admin_delete_product(product_id):
    """Delete product"""
    if pms.delete_product(product_id):
        flash('Product deleted successfully!', 'success')
    else:
        flash('Error deleting product!', 'error')
    
    return redirect(url_for('admin_products'))

@app.route('/admin/sales')
def admin_sales():
    """Admin sales management"""
    sales_data = pms.get_sales_data()
    return render_template('admin/sales.html', sales_data=sales_data)

@app.route('/admin/record_sale', methods=['GET', 'POST'])
def admin_record_sale():
    """Record a sale"""
    if request.method == 'POST':
        product_id = int(request.form['product_id'])
        quantity = int(request.form['quantity'])
        customer_name = request.form.get('customer_name', '')
        
        if pms.record_sale(product_id, quantity, customer_name):
            flash('Sale recorded successfully!', 'success')
        else:
            flash('Error recording sale!', 'error')
        
        return redirect(url_for('admin_sales'))
    
    products = pms.get_all_products()
    return render_template('admin/record_sale.html', products=products)

@app.route('/api/sales_chart')
def api_sales_chart():
    """API endpoint for sales chart data"""
    sales_data = pms.get_sales_data()
    return jsonify(sales_data)

# ==================== CART ROUTES ====================
@app.route('/api/cart')
def api_cart():
    """API endpoint to get cart data"""
    cart_items = get_cart()
    products = pms.get_all_products()
    
    # Get full product details for cart items
    cart_products = []
    total = 0
    for item in cart_items:
        product = next((p for p in products if p['id'] == item['product_id']), None)
        if product:
            item_total = product['price'] * item['quantity']
            cart_products.append({
                'id': product['id'],
                'name': product['name'],
                'price': product['price'],
                'quantity': item['quantity'],
                'total': item_total,
                'stock': product['quantity']
            })
            total += item_total
    
    return jsonify({'items': cart_products, 'total': total})

@app.route('/checkout')
def checkout():
    """Checkout page"""
    cart_items = get_cart()
    products = pms.get_all_products()
    
    # Get full product details for cart items
    cart_products = []
    total = 0
    for item in cart_items:
        product = next((p for p in products if p['id'] == item['product_id']), None)
        if product:
            item_total = product['price'] * item['quantity']
            cart_products.append({
                'id': product['id'],
                'name': product['name'],
                'price': product['price'],
                'quantity': item['quantity'],
                'total': item_total,
                'stock': product['quantity']
            })
            total += item_total
    
    return render_template('checkout.html', cart_items=cart_products, total=total)

@app.route('/cart')
def cart():
    """Redirect to checkout"""
    return redirect(url_for('checkout'))

@app.route('/cart/add/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    """Add product to cart"""
    quantity = int(request.form.get('quantity', 1))
    cart = get_cart()
    
    # Check if product already in cart
    existing_item = next((item for item in cart if item['product_id'] == product_id), None)
    
    if existing_item:
        existing_item['quantity'] += quantity
    else:
        cart.append({'product_id': product_id, 'quantity': quantity})
    
    session['cart'] = cart
    flash('Product added to cart!', 'success')
    return redirect(url_for('index'))

@app.route('/cart/update/<int:product_id>', methods=['POST'])
def update_cart(product_id):
    """Update cart item quantity"""
    quantity = int(request.form.get('quantity', 1))
    cart = get_cart()
    
    item = next((item for item in cart if item['product_id'] == product_id), None)
    if item:
        if quantity > 0:
            item['quantity'] = quantity
        else:
            cart.remove(item)
    
    session['cart'] = cart
    return jsonify({'success': True})

@app.route('/cart/remove/<int:product_id>', methods=['POST'])
def remove_from_cart(product_id):
    """Remove item from cart"""
    cart = get_cart()
    cart = [item for item in cart if item['product_id'] != product_id]
    session['cart'] = cart
    return jsonify({'success': True})

@app.route('/checkout', methods=['POST'])
def process_checkout():
    """Process checkout"""
    cart = get_cart()
    customer_name = request.form.get('customer_name', 'Guest')
    
    if not cart:
        flash('Your cart is empty!', 'error')
        return redirect(url_for('checkout'))
    
    # Process each item in cart
    success = True
    for item in cart:
        if not pms.record_sale(item['product_id'], item['quantity'], customer_name):
            success = False
            break
    
    if success:
        session['cart'] = []  # Clear cart
        flash('Order placed successfully! Thank you for your purchase!', 'success')
        return redirect(url_for('index'))
    else:
        flash('Error processing order. Please check stock availability.', 'error')
        return redirect(url_for('checkout'))

if __name__ == '__main__':
    print("🎓 School Project: Product Management System")
    print("📊 Using MySQL Database")
    print("🌐 Starting web server...")
    print("👨‍💼 Admin Dashboard: http://127.0.0.1:5000/admin")
    app.run(debug=True)