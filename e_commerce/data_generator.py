import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Generate sample e-commerce data
print("🔄 Generating sample data...")
np.random.seed(42)

# Create 1000 orders
order_ids = range(1001, 2001)
dates = [datetime(2024, 1, 1) + timedelta(days=np.random.randint(0, 365)) for _ in order_ids]
customers = [f'CUST{np.random.randint(1, 201):04d}' for _ in order_ids]
products = np.random.choice([
    'Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones', 
    'Webcam', 'Phone', 'Tablet', 'Charger', 'Cable'
], 1000)

categories = {
    'Laptop': 'Electronics', 'Mouse': 'Accessories', 
    'Keyboard': 'Accessories', 'Monitor': 'Electronics', 
    'Headphones': 'Accessories', 'Webcam': 'Electronics',
    'Phone': 'Electronics', 'Tablet': 'Electronics', 
    'Charger': 'Accessories', 'Cable': 'Accessories'
}

regions = np.random.choice(['North', 'South', 'East', 'West'], 1000)
quantities = np.random.randint(1, 5, 1000)

prices = {
    'Laptop': 50000, 'Mouse': 500, 'Keyboard': 1500, 
    'Monitor': 15000, 'Headphones': 2000, 'Webcam': 3000, 
    'Phone': 30000, 'Tablet': 25000, 'Charger': 800, 'Cable': 200
}

# Create DataFrame
df = pd.DataFrame({
    'order_id': order_ids,
    'order_date': dates,
    'customer_id': customers,
    'product': products,
    'category': [categories[p] for p in products],
    'region': regions,
    'quantity': quantities,
    'unit_price': [prices[p] for p in products]
})

df['total_amount'] = df['quantity'] * df['unit_price']

# Save to CSV
df.to_csv('data/sales_data.csv', index=False)

print("\n" + "="*60)
print("✅ SUCCESS!")
print("="*60)
print(f"Created {len(df)} orders")
print(f"Date range: {df['order_date'].min()} to {df['order_date'].max()}")
print(f"Total revenue: ₹{df['total_amount'].sum():,.2f}")
print(f"\nFile saved: data/sales_data.csv")
print("\n📊 First 5 rows:")
print(df.head())
print("\n🎯 Next step: Create exploration.py")

