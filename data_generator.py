import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from faker import Faker
import uuid

fake = Faker()

def generate_customers(num_customers=10000):
    """Generate realistic customer data 👥"""
    customers = []
    for i in range(num_customers):
        customer = {
            'customer_id': str(uuid.uuid4()),
            'first_name': fake.first_name(),
            'last_name': fake.last_name(),
            'email': fake.email(),
            'phone': fake.phone_number(),
            'registration_date': fake.date_between(start_date='-2y', end_date='today'),
            'country': fake.country(),
            'city': fake.city(),
            'age_group': random.choice(['18-25', '26-35', '36-45', '46-55', '56+']),
            'customer_segment': random.choice(['Premium', 'Standard', 'Basic'])
        }
        customers.append(customer)
    return pd.DataFrame(customers)

def generate_products(num_products=1000):
    """Générer le catalogue de produits """
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports', 'Beauty']
    products = []

    for i in range(num_products):
        category = random.choice(categories)
        product = {
            'product_id': f"PROD_{i:06d}", # Format product_id as PROD_000001, PROD_000002, etc.
            'product_name': fake.catch_phrase(),
            'category': category,
            'subcategory': f"{category}_Sub_{random.randint(1, 5)}", # Random subcategory
            'brand': fake.company(),
            'price': round(random.uniform(10, 1000), 2), # Random price between 10 and 1000
            'cost': round(random.uniform(5, 500), 2), # Random cost between 5 and 500
            'launch_date': fake.date_between(start_date='-1y', end_date='today'),
        }
        products.append(product)
    return pd.DataFrame(products)

def generate_transactions(customers_df, products_df, num_transactions=10000):
    """Generate realistic transaction data 💳"""
    transactions = []
    for i in range(num_transactions):
        customer_id = random.choice(customers_df['customer_id'].tolist())
        product_id = random.choice(products_df['product_id'].tolist())
        product_price = products_df[products_df['product_id'] == product_id]['price'].iloc[0]
        
        transaction = {
        'transaction_id': str(uuid.uuid4()),
        'customer_id': customer_id,
        'product_id': product_id,
        'quantity': random.randint(1, 5),
        'unit_price': product_price,
        'discount_amount': round(random.uniform(0, product_price * 0.3), 2),
        'transaction_date': fake.date_time_between(start_date='-1y', end_date='now'),
        'payment_method': random.choice(['Credit Card', 'Debit Card', 'PayPal', 'Cash']),
        'channel': random.choice(['Online', 'Mobile App', 'In-Store']),
        'status': random.choice(['Completed', 'Pending', 'Cancelled'])
        }
        
        # Calculate total amount
        transaction['total_amount'] = (transaction['quantity'] * transaction['unit_price']) - transaction['discount_amount']
        transactions.append(transaction)
        
    return pd.DataFrame(transactions)

# Generate and save sample data
if __name__ == "__main__":
    print("🎲 Generating sample retail data...")
   
    customers = generate_customers(10000)
    products = generate_products(1000)
    transactions = generate_transactions(customers, products, 100000)
   
    # Save to CSV
    customers.to_csv('data/raw/customers.csv', index=False)
    products.to_csv('data/raw/products.csv', index=False)
    transactions.to_csv('data/raw/transactions.csv', index=False)
   
    print("✅ Sample data generated successfully!")
   
