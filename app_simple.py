from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'school-project-secret-key'

class ProductManagementSystem:
    def __init__(self, db_name="products.db"):
        self.db_name = db_name
        self.create_tables()
    
    def get_connection(self):
        """Get SQLite database connection"""
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row  # This enables column access by name
        return conn
    
    def create_tables(self):
        """Create necessary tables if they don't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL,
                quantity INTEGER NOT NULL,
                description TEXT,
                date_added TEXT NOT NULL,
                last_updated TEXT NOT NULL
            )
        ''')
        
        # Sales table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                quantity_sold INTEGER NOT NULL,
                sale_price REAL NOT NULL,
                sale_date TEXT NOT NULL,
                FOREIGN KEY (product_id) REFERENCES products (id)
            )
        ''')
        
        conn.commit()
        conn.close()
        print("✓ Database and tables created successfully")
    
    def get_all_products(self):
        """Get all products"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products ORDER BY id')
        products = cursor.fetchall()
        conn.close()
        return products
    
    def add_product(self, name, category, price, quantity, description=""):
        """Add a new product"""
        conn = self.get_connection()
        cursor = conn.cursor()
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute('''
            INSERT INTO products (name, category, price, quantity, description, date_added, last_updated)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (name, category, price, quantity, description, current_time, current_time))
        
        conn.commit()
        conn.close()
        return True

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

if __name__ == '__main__':
    print("🎓 School Project: Product Management System")
    print("📊 Using SQLite Database (No MySQL setup required)")
    print("🌐 Starting web server...")
    app.run(debug=True)