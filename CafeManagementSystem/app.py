import os
import logging
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


# Set up logging
logging.basicConfig(level=logging.DEBUG)

# Create base class for SQLAlchemy models
class Base(DeclarativeBase):
    pass

# Initialize SQLAlchemy
db = SQLAlchemy(model_class=Base)

# Create Flask app
app = Flask(__name__)

# Load configuration from config.py
app.config.from_pyfile('config.py')
app.secret_key = app.config.get("SECRET_KEY", "dev-secret-key")  # Secret key for session management

# Set the database URI from config
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize the app with SQLAlchemy
db.init_app(app)

# Import models and create tables
with app.app_context():
    from models import MenuItem, Order, OrderItem, Category
    
    # Note: For local MySQL deployment, use the mysql_setup.sql script
    # instead of db.create_all() to create the database schema
    
    try:
        # This will create tables if they don't exist (suitable for development)
        # For production, use the mysql_setup.sql script instead
        db.create_all()
        
        # Check if Categories exist, if not create default ones
        if Category.query.count() == 0:
            categories = [
                Category(name="Hot Drinks"),
                Category(name="Cold Drinks"),
                Category(name="Pastries"),
                Category(name="Sandwiches"),
                Category(name="Desserts")
            ]
            db.session.add_all(categories)
            db.session.commit()
            logging.info("Default categories created")
    except Exception as e:
        # Log the error but don't crash the application
        # This allows the application to run even if tables already exist
        logging.error(f"Database initialization error: {e}")
        logging.info("Note: If running on a local MySQL instance, make sure you've run the mysql_setup.sql script first.")

# Routes for menu items
@app.route('/')
def index():
    return redirect(url_for('menu'))

@app.route('/menu')
def menu():
    categories = Category.query.all()
    menu_items = MenuItem.query.all()
    return render_template('menu.html', menu_items=menu_items, categories=categories)

@app.route('/menu/<int:item_id>')
def menu_item(item_id):
    item = MenuItem.query.get_or_404(item_id)
    return render_template('menu_item.html', item=item)

@app.route('/menu/add', methods=['GET', 'POST'])
def add_menu_item():
    categories = Category.query.all()
    
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        price = float(request.form.get('price'))
        category_id = int(request.form.get('category_id'))
        
        new_item = MenuItem(
            name=name,
            description=description,
            price=price,
            category_id=category_id
        )
        
        db.session.add(new_item)
        db.session.commit()
        flash('Menu item added successfully!', 'success')
        return redirect(url_for('menu'))
        
    return render_template('add_menu_item.html', categories=categories)

@app.route('/menu/edit/<int:item_id>', methods=['GET', 'POST'])
def edit_menu_item(item_id):
    item = MenuItem.query.get_or_404(item_id)
    categories = Category.query.all()
    
    if request.method == 'POST':
        item.name = request.form.get('name')
        item.description = request.form.get('description')
        item.price = float(request.form.get('price'))
        item.category_id = int(request.form.get('category_id'))
        
        db.session.commit()
        flash('Menu item updated successfully!', 'success')
        return redirect(url_for('menu_item', item_id=item.id))
        
    return render_template('edit_menu_item.html', item=item, categories=categories)

@app.route('/menu/delete/<int:item_id>', methods=['POST'])
def delete_menu_item(item_id):
    item = MenuItem.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    flash('Menu item deleted successfully!', 'success')
    return redirect(url_for('menu'))

# Routes for orders
@app.route('/orders')
def orders():
    all_orders = Order.query.order_by(Order.order_date.desc()).all()
    return render_template('orders.html', orders=all_orders)

@app.route('/place_order', methods=['GET', 'POST'])
def place_order():
    menu_items = MenuItem.query.all()
    
    if request.method == 'POST':
        customer_name = request.form.get('customer_name')
        table_number = request.form.get('table_number')
        
        # Create new order
        new_order = Order(
            customer_name=customer_name,
            table_number=table_number,
            order_date=datetime.now(),
            status="pending"
        )
        db.session.add(new_order)
        db.session.flush()  # Get the order ID
        
        # Process order items
        total_amount = 0
        for item in menu_items:
            quantity = int(request.form.get(f'quantity_{item.id}', 0))
            if quantity > 0:
                order_item = OrderItem(
                    order_id=new_order.id,
                    menu_item_id=item.id,
                    quantity=quantity,
                    unit_price=item.price
                )
                total_amount += quantity * item.price
                db.session.add(order_item)
        
        # Update order with total amount
        new_order.total_amount = total_amount
        db.session.commit()
        
        flash('Order placed successfully!', 'success')
        return redirect(url_for('orders'))
        
    return render_template('place_order.html', menu_items=menu_items)

@app.route('/order/<int:order_id>/complete', methods=['POST'])
def complete_order(order_id):
    order = Order.query.get_or_404(order_id)
    order.status = "completed"
    db.session.commit()
    flash('Order marked as completed!', 'success')
    return redirect(url_for('orders'))

@app.route('/order/<int:order_id>/cancel', methods=['POST'])
def cancel_order(order_id):
    order = Order.query.get_or_404(order_id)
    order.status = "cancelled"
    db.session.commit()
    flash('Order cancelled!', 'success')
    return redirect(url_for('orders'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
