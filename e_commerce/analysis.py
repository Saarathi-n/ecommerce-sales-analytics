import pandas as pd
import numpy as np

# Load data
df = pd.read_csv('data/sales_data.csv')
df['order_date'] = pd.to_datetime(df['order_date'])

print("="*80)
print("BUSINESS ANALYSIS REPORT - E-COMMERCE SALES")
print("="*80)

# ==================== ANALYSIS 1: Product Performance ====================
print("\n" + "="*80)
print("1️⃣ PRODUCT PERFORMANCE ANALYSIS")
print("="*80)

product_analysis = df.groupby('product').agg({
    'total_amount': 'sum',
    'order_id': 'count',
    'quantity': 'sum'
}).round(2)
product_analysis.columns = ['Total_Revenue', 'Orders', 'Units_Sold']
product_analysis = product_analysis.sort_values('Total_Revenue', ascending=False)

print("\nTop 5 Products by Revenue:")
print(product_analysis.head())

# Revenue percentage
product_analysis['Revenue_Share_%'] = (product_analysis['Total_Revenue'] / 
                                        product_analysis['Total_Revenue'].sum() * 100).round(2)
print(f"\nTop product ({product_analysis.index[0]}) contributes {product_analysis['Revenue_Share_%'].iloc[0]:.1f}% of revenue")

# ==================== ANALYSIS 2: Monthly Trends ====================
print("\n" + "="*80)
print("2️⃣ MONTHLY SALES TRENDS")
print("="*80)

df['month'] = df['order_date'].dt.to_period('M')
monthly_sales = df.groupby('month').agg({
    'order_id': 'count',
    'total_amount': 'sum',
}).round(2)
monthly_sales.columns = ['Orders', 'Revenue']
monthly_sales['Avg_Order_Value'] = (monthly_sales['Revenue'] / monthly_sales['Orders']).round(2)

print("\nMonthly Performance:")
print(monthly_sales)

# Find best and worst months
best_month = monthly_sales['Revenue'].idxmax()
worst_month = monthly_sales['Revenue'].idxmin()
print(f"\n📈 Best Month: {best_month} - ₹{monthly_sales.loc[best_month, 'Revenue']:,.2f}")
print(f"📉 Worst Month: {worst_month} - ₹{monthly_sales.loc[worst_month, 'Revenue']:,.2f}")

# ==================== ANALYSIS 3: Regional Performance ====================
print("\n" + "="*80)
print("3️⃣ REGIONAL PERFORMANCE ANALYSIS")
print("="*80)

regional_analysis = df.groupby('region').agg({
    'total_amount': ['sum', 'mean'],
    'order_id': 'count',
    'customer_id': 'nunique'
}).round(2)
regional_analysis.columns = ['Total_Revenue', 'Avg_Order_Value', 'Orders', 'Unique_Customers']
regional_analysis = regional_analysis.sort_values('Total_Revenue', ascending=False)

print("\nRegional Breakdown:")
print(regional_analysis)

# Market share by region
regional_analysis['Market_Share_%'] = (regional_analysis['Total_Revenue'] / 
                                        regional_analysis['Total_Revenue'].sum() * 100).round(2)
print(f"\nTop Region: {regional_analysis.index[0]} with {regional_analysis['Market_Share_%'].iloc[0]:.1f}% market share")

# ==================== ANALYSIS 4: Customer Analysis ====================
print("\n" + "="*80)
print("4️⃣ CUSTOMER ANALYSIS")
print("="*80)

customer_analysis = df.groupby('customer_id').agg({
    'total_amount': ['sum', 'mean'],
    'order_id': 'count'
}).round(2)
customer_analysis.columns = ['Total_Spent', 'Avg_Order', 'Order_Count']
customer_analysis = customer_analysis.sort_values('Total_Spent', ascending=False)

print("\nTop 10 Customers:")
print(customer_analysis.head(10))

# Customer segments
print(f"\nTotal Unique Customers: {len(customer_analysis)}")
print(f"Average Spend per Customer: ₹{customer_analysis['Total_Spent'].mean():,.2f}")
print(f"Top 10 customers contribute: ₹{customer_analysis.head(10)['Total_Spent'].sum():,.2f}")
top_10_pct = (customer_analysis.head(10)['Total_Spent'].sum() / df['total_amount'].sum() * 100)
print(f"That's {top_10_pct:.1f}% of total revenue!")

# ==================== ANALYSIS 5: Category Performance ====================
print("\n" + "="*80)
print("5️⃣ CATEGORY PERFORMANCE")
print("="*80)

category_analysis = df.groupby('category').agg({
    'total_amount': ['sum', 'mean'],
    'order_id': 'count',
    'quantity': 'sum'
}).round(2)
category_analysis.columns = ['Total_Revenue', 'Avg_Order', 'Orders', 'Units_Sold']

print("\nCategory Breakdown:")
print(category_analysis)

# Revenue vs Order count comparison
category_analysis['Revenue_%'] = (category_analysis['Total_Revenue'] / 
                                   category_analysis['Total_Revenue'].sum() * 100).round(2)
category_analysis['Order_%'] = (category_analysis['Orders'] / 
                                 category_analysis['Orders'].sum() * 100).round(2)
print("\nRevenue vs Order Distribution:")
print(category_analysis[['Revenue_%', 'Order_%']])

# ==================== SAVE RESULTS ====================
print("\n" + "="*80)
print("💾 SAVING ANALYSIS RESULTS")
print("="*80)

# Save all analysis results to CSV
product_analysis.to_csv('data/product_analysis.csv')
monthly_sales.to_csv('data/monthly_trends.csv')
regional_analysis.to_csv('data/regional_performance.csv')
customer_analysis.head(20).to_csv('data/top_customers.csv')
category_analysis.to_csv('data/category_performance.csv')

print("✅ Saved:")
print("   - data/product_analysis.csv")
print("   - data/monthly_trends.csv")
print("   - data/regional_performance.csv")
print("   - data/top_customers.csv")
print("   - data/category_performance.csv")

print("\n" + "="*80)
print("🎯 ANALYSIS COMPLETE!")
print("="*80)
print("\nNext step: Create visualizations.py for charts")
# ==================== MY CUSTOM ANALYSIS ====================
print("\n" + "="*80)
print("6️⃣ MY CUSTOM INSIGHT - High Value Orders")
print("="*80)

# Count orders above 50,000
high_value_orders = df[df['total_amount'] > 50000]
high_value_count = len(high_value_orders)
total_orders = len(df)

# Calculate percentage
percentage = (high_value_count / total_orders) * 100

print(f"\nTotal Orders: {total_orders}")
print(f"Orders above ₹50,000: {high_value_count}")
print(f"Percentage: {percentage:.2f}%")
print(f"\nTotal revenue from high-value orders: ₹{high_value_orders['total_amount'].sum():,.2f}")