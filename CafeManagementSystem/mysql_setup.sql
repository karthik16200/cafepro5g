-- Create database (run this first)
CREATE DATABASE IF NOT EXISTS cafe_management;

-- Use the database
USE cafe_management;

-- Create categories table
CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

-- Create menu_items table
CREATE TABLE IF NOT EXISTS menu_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price FLOAT NOT NULL,
    category_id INT NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE RESTRICT
);

-- Create orders table
CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    table_number VARCHAR(20),
    order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'pending',
    total_amount FLOAT DEFAULT 0.0
);

-- Create order_items table
CREATE TABLE IF NOT EXISTS order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    menu_item_id INT NOT NULL,
    quantity INT DEFAULT 1,
    unit_price FLOAT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (menu_item_id) REFERENCES menu_items(id) ON DELETE RESTRICT
);

-- Insert default categories
INSERT INTO categories (name) VALUES 
    ('Hot Drinks'),
    ('Cold Drinks'),
    ('Pastries'),
    ('Sandwiches'),
    ('Desserts');

-- Insert sample menu items (optional, remove if not needed)
INSERT INTO menu_items (name, description, price, category_id) VALUES
    ('Espresso', 'Strong Italian coffee', 2.50, 1),
    ('Cappuccino', 'Espresso with steamed milk and foam', 3.50, 1),
    ('Iced Coffee', 'Cold brewed coffee with ice', 3.00, 2),
    ('Croissant', 'Buttery French pastry', 2.75, 3),
    ('Chicken Sandwich', 'Grilled chicken with lettuce and mayo', 5.50, 4),
    ('Chocolate Cake', 'Rich chocolate cake with frosting', 4.50, 5);
