import pandas as pd

# Load data
print("📂 Loading data...")
df = pd.read_csv('data/sales_data.csv')

print("\n" + "="*70)
print("DATA EXPLORATION REPORT")
print("="*70)

# 1. Basic Info
print("\n1️⃣ DATASET OVERVIEW:")
print(f"   Total Orders: {len(df):,}")
print(f"   Unique Customers: {df['customer_id'].nunique():,}")
print(f"   Unique Products: {df['product'].nunique()}")
print(f"   Date Range: {df['order_date'].min()} to {df['order_date'].max()}")

# 2. Data Quality
print("\n2️⃣ DATA QUALITY CHECK:")
missing = df.isnull().sum()
if missing.sum() == 0:
    print("   ✅ No missing values!")
else:
    print(f"   ⚠️  Missing values:\n{missing[missing > 0]}")

duplicates = df.duplicated().sum()
print(f"   Duplicate rows: {duplicates}")

# 3. Sales Statistics
print("\n3️⃣ SALES STATISTICS:")
print(f"   Total Revenue: ₹{df['total_amount'].sum():,.2f}")
print(f"   Average Order: ₹{df['total_amount'].mean():,.2f}")
print(f"   Median Order: ₹{df['total_amount'].median():,.2f}")
print(f"   Highest Order: ₹{df['total_amount'].max():,.2f}")
print(f"   Lowest Order: ₹{df['total_amount'].min():,.2f}")

# 4. Top Products
print("\n4️⃣ TOP 5 PRODUCTS BY ORDER COUNT:")
top_products = df['product'].value_counts().head()
for product, count in top_products.items():
    print(f"   {product}: {count} orders")

# 5. Regional Distribution
print("\n5️⃣ ORDERS BY REGION:")
regions = df['region'].value_counts()
for region, count in regions.items():
    print(f"   {region}: {count} orders ({count/len(df)*100:.1f}%)")

# 6. Category Split
print("\n6️⃣ REVENUE BY CATEGORY:")
category_revenue = df.groupby('category')['total_amount'].sum()
for category, revenue in category_revenue.items():
    pct = revenue / df['total_amount'].sum() * 100
    print(f"   {category}: ₹{revenue:,.2f} ({pct:.1f}%)")

print("\n" + "="*70)
print("✅ Exploration Complete!")
print("="*70)
print("\n🎯 Next: Create analysis.py for deeper insights")