import csv
from pathlib import Path

DATA_FILE = Path("data/sales_2026.csv")
REPORT_FILE = Path("reports/monthly_sales_report.md")

total_sales = 0
total_quantity = 0
transactions = 0
product_totals = {}

with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        quantity = int(row["quantity"])
        price = float(row["price"])
        amount = quantity * price

        total_sales += amount
        total_quantity += quantity
        transactions += 1

        if product not in product_totals:
            product_totals[product] = 0

        product_totals[product] += amount

report_lines = []
report_lines.append("# Monthly Sales Report")
report_lines.append("")
report_lines.append(f"Total Transactions: {transactions}")
report_lines.append(f"Total Quantity Sold: {total_quantity}")
report_lines.append(f"Total Sales: PHP {total_sales:,.2f}")
report_lines.append("")
report_lines.append("## Sales by Product")
report_lines.append("")

for product, amount in product_totals.items():
    report_lines.append(f"- {product}: PHP {amount:,.2f}")

REPORT_FILE.write_text("\n".join(report_lines), encoding="utf-8")

print("Report generated successfully:")
print(REPORT_FILE)
