# Week 2 - Sales Data Analysis WITHOUT Pandas
import csv
from collections import defaultdict

# 1. Sample Data - sales.csv file-a create pannrom
# Unakku already csv irundha, indha part vendaam
with open('sales.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Date','Product','Quantity','Price','Region'])
    writer.writerow(['2024-01-01','Laptop',2,50000,'Chennai'])
    writer.writerow(['2024-01-02','Mobile',5,20000,'Madurai'])
    writer.writerow(['2024-01-03','Laptop',1,50000,'Chennai'])
    writer.writerow(['2024-01-04','Tablet',3,15000,'Coimbatore'])
    writer.writerow(['2024-01-05','Mobile',4,20000,'Trichy'])

# 2. Data Read pannrom
total_revenue = 0
product_sales = defaultdict(int)
product_qty = defaultdict(int)
region_sales = defaultdict(int)

with open('sales.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        qty = int(row['Quantity'])
        price = int(row['Price'])
        total = qty * price

        total_revenue += total
        product_sales[row['Product']] += total
        product_qty[row['Product']] += qty
        region_sales[row['Region']] += total

# 3. Results Print pannrom
print("Total Revenue:", total_revenue)
print("\nProduct-wise Sales:")
for product, sales in product_sales.items():
    print(product, ":", sales)

print("\nBest Selling Product (Quantity):")
best = max(product_qty, key=product_qty.get)
print(best, "-", product_qty[best], "pieces")

print("\nRegion-wise Sales:")
for region, sales in region_sales.items():
    print(region, ":", sales)

# 4. Simple Bar Graph - matplotlib vendaam, * vachu
print("\n--- Product Sales Graph ---")
for product, sales in product_sales.items():
    bars = '*' * (sales // 10000)
    print(product, "|", bars, sales)