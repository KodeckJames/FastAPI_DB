# database_init.py
"""
Database initialization script
Run this script to create tables and insert sample data
"""

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from main import Base, Product, Category, User, Order, OrderItem
import os
from dotenv import load_dotenv

load_dotenv()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:password@localhost/ecommerce_store")

def init_database():
    """Initialize database with tables and sample data"""
    engine = create_engine(DATABASE_URL, echo=True)
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully!")
    
    # Create session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_categories = db.query(Category).count()
        if existing_categories > 0:
            print("⚠️  Sample data already exists. Skipping data insertion.")
            return
        
        # Insert sample categories
        categories_data = [
            {"category_name": "Electronics", "description": "Electronic devices and accessories"},
            {"category_name": "Computers", "description": "Computers and computer accessories"},
            {"category_name": "Smartphones", "description": "Mobile phones and accessories"},
            {"category_name": "Home & Garden", "description": "Home improvement and garden items"},
            {"category_name": "Clothing", "description": "Apparel and fashion items"},
        ]
        
        categories = []
        for cat_data in categories_data:
            category = Category(**cat_data)
            db.add(category)
            categories.append(category)
        
        db.commit()
        print("✅ Categories inserted successfully!")
        
        # Insert sample users
        users_data = [
            {
                "username": "john_doe",
                "email": "john.doe@email.com",
                "password_hash": "$2b$12$hashedpassword1",
                "first_name": "John",
                "last_name": "Doe",
                "phone": "+1-555-0101",
                "user_type": "customer"
            },
            {
                "username": "jane_smith",
                "email": "jane.smith@email.com",
                "password_hash": "$2b$12$hashedpassword2",
                "first_name": "Jane",
                "last_name": "Smith",
                "phone": "+1-555-0102",
                "user_type": "customer"
            },
            {
                "username": "admin_user",
                "email": "admin@store.com",
                "password_hash": "$2b$12$hashedpassword3",
                "first_name": "Admin",
                "last_name": "User",
                "phone": "+1-555-0100",
                "user_type": "admin"
            }
        ]
        
        users = []
        for user_data in users_data:
            user = User(**user_data)
            db.add(user)
            users.append(user)
        
        db.commit()
        print("✅ Users inserted successfully!")
        
        # Insert sample products
        products_data = [
            {
                "product_name": "iPhone 15 Pro",
                "description": "Latest iPhone with A17 Pro chip",
                "sku": "IPH15PRO128",
                "category_id": 3,  # Smartphones
                "price": 999.99,
                "stock_quantity": 50,
                "brand": "Apple"
            },
            {
                "product_name": "MacBook Air M2",
                "description": "13-inch laptop with M2 chip",
                "sku": "MBA13M2256",
                "category_id": 2,  # Computers
                "price": 1199.99,
                "stock_quantity": 25,
                "brand": "Apple"
            },
            {
                "product_name": "Samsung Galaxy S24",
                "description": "Android smartphone with AI features",
                "sku": "SGS24128",
                "category_id": 3,  # Smartphones
                "price": 799.99,
                "stock_quantity": 75,
                "brand": "Samsung"
            },
            {
                "product_name": "Dell XPS 13",
                "description": "Premium ultrabook",
                "sku": "DELLXPS13",
                "category_id": 2,  # Computers
                "price": 1099.99,
                "stock_quantity": 30,
                "brand": "Dell"
            },
            {
                "product_name": "Wireless Headphones",
                "description": "Noise-cancelling Bluetooth headphones",
                "sku": "WHBTH001",
                "category_id": 1,  # Electronics
                "price": 199.99,
                "stock_quantity": 100,
                "brand": "Sony"
            }
        ]
        
        products = []
        for prod_data in products_data:
            product = Product(**prod_data)
            db.add(product)
            products.append(product)
        
        db.commit()
        print("✅ Products inserted successfully!")
        
        print("🎉 Database initialization completed successfully!")
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    init_database()