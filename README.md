# E-commerce Database Management System & FastAPI CRUD Application

This project consists of a complete relational database management system for an e-commerce store built with MySQL and a FastAPI application providing comprehensive CRUD operations.

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Database Schema](#database-schema)
- [API Features](#api-features)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Database Structure](#database-structure)
- [Testing](#testing)

## 🚀 Project Overview

### Question 1: Database Management System
- **Technology**: MySQL
- **Type**: Relational Database
- **Domain**: E-commerce Store
- **Features**: Complete schema with proper relationships, constraints, and triggers

### Question 2: FastAPI CRUD Application
- **Framework**: FastAPI (Python)
- **ORM**: SQLAlchemy
- **Features**: Full CRUD operations for Products and Orders
- **Documentation**: Auto-generated API docs with Swagger UI

## 🗄️ Database Schema

The database includes 14+ interconnected tables representing a complete e-commerce system:

### Core Entities
- **Users**: Customer and admin accounts
- **Products**: Product catalog with categories
- **Orders**: Customer orders with status tracking
- **Order Items**: Products within orders (many-to-many)
- **Categories**: Product categorization with hierarchy

### Supporting Entities
- **Addresses**: User shipping/billing addresses
- **Shopping Cart**: Persistent cart items
- **Product Reviews**: Customer feedback system
- **Coupons**: Discount and promotion system
- **Payment Methods**: Stored payment information
- **Payment Transactions**: Payment processing history
- **Wishlist**: User favorite products
- **Product Images**: Product photo management

### Relationships Implemented
- **One-to-Many**: Users → Orders, Categories → Products
- **Many-to-Many**: Orders ↔ Products (via Order Items), Users ↔ Products (via Reviews)
- **One-to-One**: Orders → Billing Address, Orders → Shipping Address
- **Self-referencing**: Categories (parent-child hierarchy)

## ⚡ API Features

### Products CRUD
- ✅ Create new products
- ✅ Read products with filtering and pagination
- ✅ Update product information
- ✅ Soft delete products
- ✅ Search products by name
- ✅ Filter by category
- ✅ Stock management

### Orders CRUD
- ✅ Create orders with multiple items
- ✅ Read orders with filtering
- ✅ Update order status
- ✅ Cancel orders with stock restoration
- ✅ Add/modify order items
- ✅ Order status tracking
- ✅ Payment status management

### Additional Features
- 📊 Statistics endpoints
- 🔍 Advanced filtering and pagination
- 📝 Comprehensive data validation
- 🚨 Error handling with proper HTTP status codes
- 📖 Auto-generated API documentation
- 🔒 Data integrity constraints

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- MySQL 5.7+ or MariaDB 10.3+
- pip (Python package manager)

### Step 1: Clone and Setup
```bash
# Clone the repository or create project directory
mkdir ecommerce-project
cd ecommerce-project

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Database Setup
```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE ecommerce_store;
exit

# Run the SQL schema file
mysql -u root -p ecommerce_store < ecommerce_schema.sql
```

### Step 4: Environment Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your database credentials
DATABASE_URL=mysql+pymysql://username:password@localhost/ecommerce_store
```

### Step 5: Initialize Database (Optional)
```bash
# Run database initialization script for sample data
python database_init.py
```

## 🚀 Usage

### Start the FastAPI Server
```bash
# Development server with auto-reload
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Production server
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Access the Application
- **API Server**: http://localhost:8000
- **Interactive API Docs**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

## 📡 API Endpoints

### Products Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/products/` | Create a new product |
| `GET` | `/products/` | Get all products (with filters) |
| `GET` | `/products/{id}` | Get specific product |
| `PUT` | `/products/{id}` | Update product |
| `DELETE` | `/products/{id}` | Delete product (soft delete) |

#### Product Filtering Parameters
```
GET /products/?skip=0&limit=10&search=iPhone&category_id=3
```

### Orders Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/orders/` | Create new order with items |
| `GET` | `/orders/` | Get all orders (with filters) |
| `GET` | `/orders/{id}` | Get specific order |
| `PUT` | `/orders/{id}` | Update order status |
| `DELETE` | `/orders/{id}` | Cancel order |
| `GET` | `/orders/{id}/items` | Get order items |
| `POST` | `/orders/{id}/items` | Add item to order |

#### Order Filtering Parameters
```
GET /orders/?user_id=1&status=pending&skip=0&limit=10
```

### Statistics Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/stats/products` | Product statistics |
| `GET` | `/stats/orders` | Order statistics |
| `GET` | `/health` | Health check |

## 📊 Request/Response Examples

### Create Product
```json
POST /products/
{
  "product_name": "iPhone 15 Pro Max",
  "description": "Latest iPhone with titanium design",
  "sku": "IPH15PROMAX256",
  "category_id": 3,
  "price": 1199.99,
  "stock_quantity": 25,
  "brand": "Apple"
}
```

### Create Order
```json
POST /orders/
Body:
{
  "user_id": 1,
  "order_number": "ORD-2024-003",
  "subtotal": 1199.99,
  "tax_amount": 96.00,
  "shipping_cost": 15.99,
  "total_amount": 1311.98
}

Order Items:
[
  {
    "product_id": 1,
    "quantity": 1,
    "unit_price": 1199.99
  }
]
```

### Update Order Status
```json
PUT /orders/1
{
  "order_status": "shipped",
  "shipped_date": "2024-01-15T10:30:00"
}
```

## 🏗️ Database Structure

### Key Constraints Implemented
- **Primary Keys**: Auto-incrementing integers for all tables
- **Foreign Keys**: Proper referential integrity
- **Unique Constraints**: SKUs, emails, usernames, order numbers
- **Check Constraints**: Price validation, quantity validation, rating ranges
- **Not Null Constraints**: Required fields validation

### Indexes Created
- Primary key indexes (automatic)
- Foreign key indexes for performance
- Search indexes on commonly queried fields
- Composite indexes for complex queries
- Full-text search indexes for product search

### Triggers Implemented
- Automatic stock quantity updates after orders
- Order item total price calculation
- Coupon usage tracking
- Timestamp management

## 🧪 Testing

### Using the Interactive API Documentation
1. Navigate to `http://localhost:8000/docs`
2. Use the "Try it out" feature for each endpoint
3. View request/response schemas and examples

### Sample API Calls with cURL

```bash
# Get all products
curl -X GET "http://localhost:8000/products/" -H "accept: application/json"

# Create a product
curl -X POST "http://localhost:8000/products/" \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Test Product",
    "sku": "TEST001",
    "category_id": 1,
    "price": 99.99,
    "stock_quantity": 10
  }'

# Get orders for a user
curl -X GET "http://localhost:8000/orders/?user_id=1" -H "accept: application/json"

# Get statistics
curl -X GET "http://localhost:8000/stats/products" -H "accept: application/json"
```

### Database Testing
```sql
-- Test product insertion
INSERT INTO products (product_name, sku, category_id, price, stock_quantity) 
VALUES ('Test Product', 'TEST001', 1, 99.99, 10);

-- Test order creation
INSERT INTO orders (user_id, order_number, subtotal, total_amount) 
VALUES (1, 'TEST-ORDER-001', 99.99, 99.99);

-- Verify relationships
SELECT p.product_name, c.category_name 
FROM products p 
JOIN categories c ON p.category_id = c.category_id;
```

## 🔧 Configuration

### Environment Variables
```env
DATABASE_URL=mysql+pymysql://username:password@localhost/ecommerce_store
DEBUG=True
SECRET_KEY=your-secret-key-here
```

### Database Connection Pool Settings
The application uses SQLAlchemy's connection pooling with sensible defaults. For production, consider adjusting:
- Pool size
- Connection timeout
- Pool recycle time

## 📝 Error Handling

The API includes comprehensive error handling:
- **400**: Bad Request (validation errors)
- **404**: Not Found (resource doesn't exist)
- **422**: Unprocessable Entity (data validation)
- **500**: Internal Server Error (unexpected errors)

## 🚀 Production Deployment

### Recommended Settings
```bash
# Production server with multiple workers
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# With SSL (if using reverse proxy)
uvicorn main:app --host 127.0.0.1 --port 8000 --workers 4
```

### Security Considerations
- Use environment variables for sensitive data
- Implement proper authentication/authorization
- Use HTTPS in production
- Configure CORS appropriately
- Implement rate limiting
- Use database connection pooling



---

**Note**: This implementation provides a solid foundation for an e-commerce system but should be extended with additional features like authentication, payment processing, email notifications, and comprehensive testing for production use.
