import sys
import os
import random
from datetime import datetime, timedelta

# Add the parent directory to sys.path to import database module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.models import SessionLocal, init_db, Region, Category, Product, Customer, Sale

def seed_data():
    db = SessionLocal()
    
    # 1. Create Regions
    regions = [Region(name=n) for n in ["North America", "Europe", "Asia-Pacific", "Latin America", "Middle East"]]
    db.add_all(regions)
    db.commit()
    
    # 2. Create Categories
    categories = [
        Category(name="Electronics", description="Gadgets, computers, and more"),
        Category(name="Furniture", description="Home and office furniture"),
        Category(name="Clothing", description="Apparel and accessories"),
        Category(name="Groceries", description="Daily essentials and food items")
    ]
    db.add_all(categories)
    db.commit()
    
    # 3. Create Products
    products_data = [
        ("Laptop", 1200.0, 1), ("Smartphone", 800.0, 1), ("Headphones", 150.0, 1),
        ("Desk Chair", 250.0, 2), ("Office Desk", 500.0, 2), ("Bookshelf", 180.0, 2),
        ("T-Shirt", 25.0, 3), ("Jeans", 60.0, 3), ("Jacket", 120.0, 3),
        ("Coffee Beans", 15.0, 4), ("Milk", 4.0, 4), ("Bread", 3.5, 4)
    ]
    products = [Product(name=n, price=p, category_id=c) for n, p, c in products_data]
    db.add_all(products)
    db.commit()
    
    # 4. Create Customers
    customers = []
    for i in range(20):
        customers.append(Customer(
            name=f"Customer {i+1}",
            email=f"customer{i+1}@example.com",
            region_id=random.choice(regions).id
        ))
    db.add_all(customers)
    db.commit()
    
    # 5. Create Sales (Last 6 months)
    start_date = datetime.now() - timedelta(days=180)
    sales = []
    for _ in range(200):
        product = random.choice(products)
        customer = random.choice(customers)
        quantity = random.randint(1, 5)
        sale_date = start_date + timedelta(days=random.randint(0, 180), hours=random.randint(0, 23))
        
        sales.append(Sale(
            product_id=product.id,
            customer_id=customer.id,
            quantity=quantity,
            total_price=product.price * quantity,
            sale_date=sale_date
        ))
    db.add_all(sales)
    db.commit()
    
    print("Database seeded successfully!")
    db.close()

if __name__ == "__main__":
    init_db()
    seed_data()
