import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('Superstore.csv', encoding='latin-1')
print(df)
print(df.isnull().sum())
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
Category_Analysis = df.groupby('Category').agg(Total_Sales = ('Sales','sum'),Total_profit = ('Profit','sum'),
                                              Order_count = ('Order ID','count')).round(2)
print(Category_Analysis)
Category_Analysis['Profit_Margin'] = Category_Analysis['Total_profit']/Category_Analysis['Total_Sales']*100
print(Category_Analysis)
# ── Chart 1: Sales vs Profit by Category ─────────────────────────
fig, axes = plt.subplots(1,2,figsize=(12,5))
# Chart 1a — Sales by Category
axes[0].bar(Category_Analysis.index,
            Category_Analysis['Total_Sales'],
            color=['#2196F3', '#4CAF50', '#FF9800'])

axes[0].set_title('Total Sales by Category', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Category')
axes[0].set_ylabel('Sales ($)')
axes[1].bar(Category_Analysis.index,
            Category_Analysis['Total_profit'],
            color=['#2196F3', '#4CAF50', '#FF9800'])
axes[1].set_title('Total Profit by Category', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Category')
axes[1].set_ylabel('Profit ($)')
plt.tight_layout()
plt.savefig('category_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
df['Year_month'] = df['Order Date'].dt.to_period('M')
Monthly_sale = df.groupby('Year_month')['Sales'].sum().reset_index()
Monthly_sale['Year_month'] = Monthly_sale['Year_month'].astype('str')
print(df)
plt.figure(figsize=(12,5))
plt.plot(
    Monthly_sale['Year_month'],
    Monthly_sale['Sales'],
    color='#2196F3',
    linewidth=2,
    marker='o',
    markersize=4
)
plt.title('Monthly Sales by Category', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Sales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(
    'Monthly_sales_by_category.png',
    dpi=150,
    bbox_inches='tight'
)
plt.show()
print("Monthly sales by category saved!")
pivot = df.pivot_table(
    values='Profit',    # What to calculate
    index='Region',     # rows
    columns='Category', # Columns
    aggfunc=sum         # How to Calculate
).round(0)
print(pivot)
plt.figure(figsize=(12,5))
sns.heatmap(
    pivot,
    annot=True,
    fmt = '0f',
    cmap= 'RdYlGn',
    linewidths=0.5
)
plt.title('Profit by region and category', fontsize=14, fontweight='bold')
plt.xlabel('Region')
plt.ylabel('Category')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(
    'Profit_by_region_category.png',
)
plt.tight_layout()
plt.savefig('Profit by region and category.png', dpi=150, bbox_inches='tight')
plt.show()
print("Profit by region and category!")
plt.show()

Product_Profit =df.groupby('Product Name')['Profit'].sum().round(2)
top_loses = Product_Profit.sort_values().head(10)
print("Top 10 loss Making Product")
print(top_loses)
print('Discount Impact')
Discount_Impact = df.groupby('Discount')[['Sales','Profit']].mean().round(2)
print(Discount_Impact)
