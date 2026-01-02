import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set professional style
sns.set_theme(style='whitegrid')
plt.rcParams['figure.facecolor'] = 'white'

# Load data
df = pd.read_csv('data/sales_data.csv')
df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.strftime('%b')

print("🎨 Creating visualizations...")

# Create figure with 6 subplots
fig = plt.figure(figsize=(18, 12))
fig.suptitle('E-Commerce Sales Analytics Dashboard', fontsize=24, fontweight='bold', y=0.995)

# ==================== CHART 1: Top Products by Revenue ====================
ax1 = plt.subplot(2, 3, 1)
product_revenue = df.groupby('product')['total_amount'].sum().sort_values(ascending=False).head(5)
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
ax1.barh(range(len(product_revenue)), product_revenue.values, color=colors)
ax1.set_yticks(range(len(product_revenue)))
ax1.set_yticklabels(product_revenue.index)
ax1.set_xlabel('Revenue (₹)', fontsize=11, fontweight='bold')
ax1.set_title('Top 5 Products by Revenue', fontsize=13, fontweight='bold', pad=10)
ax1.invert_yaxis()
# Add value labels
for i, v in enumerate(product_revenue.values):
    ax1.text(v, i, f' ₹{v:,.0f}', va='center', fontsize=9)

# ==================== CHART 2: Monthly Sales Trend ====================
ax2 = plt.subplot(2, 3, 2)
month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
monthly = df.groupby('month')['total_amount'].sum().reindex(month_order).dropna()
ax2.plot(range(len(monthly)), monthly.values, marker='o', linewidth=3, 
         markersize=10, color='#2E86AB', markerfacecolor='#FF6B6B', markeredgewidth=2)
ax2.set_xticks(range(len(monthly)))
ax2.set_xticklabels(monthly.index, rotation=45)
ax2.set_ylabel('Revenue (₹)', fontsize=11, fontweight='bold')
ax2.set_title('Monthly Sales Trend', fontsize=13, fontweight='bold', pad=10)
ax2.grid(True, alpha=0.3)
# Highlight peak month
peak_idx = monthly.values.argmax()
ax2.annotate('Peak!', xy=(peak_idx, monthly.values[peak_idx]), 
             xytext=(peak_idx, monthly.values[peak_idx] * 1.1),
             arrowprops=dict(arrowstyle='->', color='red', lw=2),
             fontsize=10, fontweight='bold', color='red')

# ==================== CHART 3: Regional Performance ====================
ax3 = plt.subplot(2, 3, 3)
regional = df.groupby('region')['total_amount'].sum().sort_values(ascending=False)
colors_region = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFEAA7']
bars = ax3.bar(regional.index, regional.values, color=colors_region, edgecolor='black', linewidth=1.5)
ax3.set_ylabel('Revenue (₹)', fontsize=11, fontweight='bold')
ax3.set_title('Sales by Region', fontsize=13, fontweight='bold', pad=10)
ax3.set_ylim(0, regional.values.max() * 1.15)
# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2., height,
             f'₹{height:,.0f}',
             ha='center', va='bottom', fontsize=9, fontweight='bold')

# ==================== CHART 4: Category Revenue Distribution ====================
ax4 = plt.subplot(2, 3, 4)
category = df.groupby('category')['total_amount'].sum()
colors_pie = ['#FF6B6B', '#4ECDC4']
wedges, texts, autotexts = ax4.pie(category.values, labels=category.index, autopct='%1.1f%%',
                                     startangle=90, colors=colors_pie, textprops={'fontsize': 11})
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(12)
ax4.set_title('Revenue by Category', fontsize=13, fontweight='bold', pad=10)

# ==================== CHART 5: Order Value Distribution ====================
ax5 = plt.subplot(2, 3, 5)
sns.histplot(df['total_amount'], bins=30, kde=True, color='#95E1D3', 
             edgecolor='black', linewidth=1.2, ax=ax5)
ax5.set_xlabel('Order Amount (₹)', fontsize=11, fontweight='bold')
ax5.set_ylabel('Frequency', fontsize=11, fontweight='bold')
ax5.set_title('Order Value Distribution', fontsize=13, fontweight='bold', pad=10)
# Add median line
median_val = df['total_amount'].median()
ax5.axvline(median_val, color='red', linestyle='--', linewidth=2, label=f'Median: ₹{median_val:,.0f}')
ax5.legend()

# ==================== CHART 6: Top 10 Customers ====================
ax6 = plt.subplot(2, 3, 6)
top_customers = df.groupby('customer_id')['total_amount'].sum().sort_values(ascending=False).head(10)
colors_cust = plt.cm.Greens(range(100, 255, 15))[:10]
ax6.barh(range(len(top_customers)), top_customers.values, color=colors_cust, edgecolor='black', linewidth=1)
ax6.set_yticks(range(len(top_customers)))
ax6.set_yticklabels(top_customers.index, fontsize=9)
ax6.set_xlabel('Total Spent (₹)', fontsize=11, fontweight='bold')
ax6.set_title('Top 10 Customers', fontsize=13, fontweight='bold', pad=10)
ax6.invert_yaxis()
# Add value labels
for i, v in enumerate(top_customers.values):
    ax6.text(v, i, f' ₹{v:,.0f}', va='center', fontsize=8)

plt.tight_layout()

# Save the dashboard
plt.savefig('visualizations/sales_dashboard.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✅ Dashboard saved: visualizations/sales_dashboard.png")
print("   High quality (300 DPI) - Ready for presentations!")

plt.show()
print("\n🎯 Next: Create README.md to document your findings")