import csv

print("Extracting data...")
with open('sales.csv', 'r') as file:
    reader = csv.DictReader(file)
    data = list(reader)

print(f"Total rows: {len(data)}")

print("Transforming data...")
cleaned_data = []
for row in data:
    if not row['amount'] or not row['product']:
        continue
    amount = float(row['amount'])
    total_amount = amount * 1.18
    cleaned_data.append({
        'product': row['product'].strip().upper(),
        'amount': amount,
        'total_with_tax': round(total_amount, 2),
        'city': row['city'].strip()
    })

print(f"Cleaned rows: {len(cleaned_data)}")

print("Loading data...")
with open('cleaned_sales.csv', 'w', newline='') as file:
    fieldnames = ['product', 'amount', 'total_with_tax', 'city']
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(cleaned_data)

print("ETL Pipeline Completed Successfully!")
