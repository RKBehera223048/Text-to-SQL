import sqlite3
import pandas as pd
from sqlalchemy import create_engine, text
from typing import Tuple, Optional
import os


class DatabaseHandler:
    def __init__(self, db_path: str = "data/sample.db"):
        self.db_path = db_path
        self.engine = create_engine(f'sqlite:///{db_path}')
        self._initialize_sample_db()
    
    def _initialize_sample_db(self):
        if not os.path.exists(self.db_path):
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            self._create_sample_data()
    
    def _create_sample_data(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY,
                customer_name TEXT NOT NULL,
                email TEXT UNIQUE,
                country TEXT,
                signup_date DATE
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY,
                product_name TEXT NOT NULL,
                category TEXT,
                price REAL,
                stock_quantity INTEGER
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                order_date DATE,
                total_amount REAL,
                status TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS order_items (
                order_item_id INTEGER PRIMARY KEY,
                order_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                unit_price REAL,
                FOREIGN KEY (order_id) REFERENCES orders(order_id),
                FOREIGN KEY (product_id) REFERENCES products(product_id)
            )
        ''')
        
        customers_data = [
            (1, 'John Smith', 'john.smith@email.com', 'USA', '2024-01-15'),
            (2, 'Emma Johnson', 'emma.j@email.com', 'UK', '2024-02-20'),
            (3, 'Michael Brown', 'michael.b@email.com', 'Canada', '2024-03-10'),
            (4, 'Sophia Davis', 'sophia.d@email.com', 'Australia', '2024-04-05'),
            (5, 'Oliver Wilson', 'oliver.w@email.com', 'USA', '2024-05-12'),
            (6, 'Isabella Martinez', 'isabella.m@email.com', 'Spain', '2024-06-18'),
            (7, 'James Anderson', 'james.a@email.com', 'UK', '2024-07-22'),
            (8, 'Ava Taylor', 'ava.t@email.com', 'Canada', '2024-08-30'),
        ]
        cursor.executemany('INSERT OR IGNORE INTO customers VALUES (?,?,?,?,?)', customers_data)
        
        products_data = [
            (1, 'Laptop Pro 15', 'Electronics', 1299.99, 45),
            (2, 'Wireless Mouse', 'Electronics', 29.99, 200),
            (3, 'USB-C Hub', 'Electronics', 49.99, 150),
            (4, 'Desk Chair Ergonomic', 'Furniture', 299.99, 30),
            (5, 'Standing Desk', 'Furniture', 499.99, 20),
            (6, 'Monitor 27 inch', 'Electronics', 349.99, 60),
            (7, 'Keyboard Mechanical', 'Electronics', 129.99, 80),
            (8, 'Webcam HD', 'Electronics', 79.99, 100),
            (9, 'Desk Lamp LED', 'Furniture', 39.99, 120),
            (10, 'Notebook Set', 'Stationery', 15.99, 300),
        ]
        cursor.executemany('INSERT OR IGNORE INTO products VALUES (?,?,?,?,?)', products_data)
        
        orders_data = [
            (1, 1, '2024-09-01', 1379.98, 'Completed'),
            (2, 2, '2024-09-05', 299.99, 'Completed'),
            (3, 3, '2024-09-10', 849.97, 'Completed'),
            (4, 4, '2024-09-15', 1299.99, 'Shipped'),
            (5, 5, '2024-09-20', 629.97, 'Processing'),
            (6, 1, '2024-10-01', 159.98, 'Completed'),
            (7, 6, '2024-10-05', 799.98, 'Completed'),
            (8, 7, '2024-10-10', 499.99, 'Shipped'),
        ]
        cursor.executemany('INSERT OR IGNORE INTO orders VALUES (?,?,?,?,?)', orders_data)
        
        order_items_data = [
            (1, 1, 1, 1, 1299.99),
            (2, 1, 3, 1, 49.99),
            (3, 1, 2, 1, 29.99),
            (4, 2, 4, 1, 299.99),
            (5, 3, 6, 2, 349.99),
            (6, 3, 7, 1, 129.99),
            (7, 4, 1, 1, 1299.99),
            (8, 5, 5, 1, 499.99),
            (9, 5, 7, 1, 129.99),
            (10, 6, 2, 2, 29.99),
            (11, 6, 10, 5, 15.99),
            (12, 7, 5, 1, 499.99),
            (13, 7, 4, 1, 299.99),
            (14, 8, 5, 1, 499.99),
        ]
        cursor.executemany('INSERT OR IGNORE INTO order_items VALUES (?,?,?,?,?)', order_items_data)
        
        conn.commit()
        conn.close()
    
    def execute_query(self, sql_query: str) -> Tuple[bool, Optional[pd.DataFrame], Optional[str]]:
        try:
            sql_query = sql_query.strip()
            if sql_query.endswith(';'):
                sql_query = sql_query[:-1]
            
            if any(keyword in sql_query.upper() for keyword in ['DROP', 'DELETE', 'TRUNCATE', 'ALTER']):
                return False, None, "For safety, destructive queries (DROP, DELETE, TRUNCATE, ALTER) are not allowed."
            
            with self.engine.connect() as connection:
                result = pd.read_sql_query(text(sql_query), connection)
                return True, result, None
                
        except Exception as e:
            return False, None, f"Query execution error: {str(e)}"
    
    def get_schema_info(self) -> str:
        try:
            with self.engine.connect() as connection:
                tables_query = "SELECT name FROM sqlite_master WHERE type='table'"
                tables = pd.read_sql_query(text(tables_query), connection)
                
                schema_info = "Database Schema:\n\n"
                for table in tables['name']:
                    schema_info += f"Table: {table}\n"
                    columns_query = f"PRAGMA table_info({table})"
                    columns = pd.read_sql_query(text(columns_query), connection)
                    for _, col in columns.iterrows():
                        schema_info += f"  - {col['name']} ({col['type']})\n"
                    schema_info += "\n"
                
                return schema_info
        except Exception as e:
            return f"Error fetching schema: {str(e)}"
