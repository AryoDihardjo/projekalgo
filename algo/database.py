import sqlite3
import os
from datetime import datetime

DB_NAME = "penggilingan_padi.db"

def get_db_connection():
    """Create and return database connection"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Initialize database with required tables"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            address TEXT,
            created_at TEXT NOT NULL
        )
    ''')
    
    # Create prices table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            price_per_kg REAL NOT NULL,
            effective_date TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    
    # Create transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            weight_kg REAL NOT NULL,
            price_per_kg REAL NOT NULL,
            total_cost REAL NOT NULL,
            date TEXT NOT NULL,
            operator_name TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    ''')
    
    # Create users table for authentication
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    
    # Insert default admin user if not exists
    cursor.execute('SELECT COUNT(*) FROM users WHERE role = ?', ('admin',))
    if cursor.fetchone()[0] == 0:
        cursor.execute('''
            INSERT INTO users (username, password, role, created_at)
            VALUES (?, ?, ?, ?)
        ''', ('admin', 'admin123', 'admin', datetime.now().isoformat()))
    
    # Insert default operator user if not exists
    cursor.execute('SELECT COUNT(*) FROM users WHERE role = ?', ('operator',))
    if cursor.fetchone()[0] == 0:
        cursor.execute('''
            INSERT INTO users (username, password, role, created_at)
            VALUES (?, ?, ?, ?)
        ''', ('operator', 'operator123', 'operator', datetime.now().isoformat()))
    
    # Insert default price if not exists
    cursor.execute('SELECT COUNT(*) FROM prices')
    if cursor.fetchone()[0] == 0:
        cursor.execute('''
            INSERT INTO prices (price_per_kg, effective_date, created_at)
            VALUES (?, ?, ?)
        ''', (500.0, datetime.now().isoformat(), datetime.now().isoformat()))
    
    conn.commit()
    conn.close()
    print(f"Database '{DB_NAME}' initialized successfully!")

