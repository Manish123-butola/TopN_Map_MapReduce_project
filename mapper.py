import csv
import sys

reader = csv.reader(sys.stdin)
next(reader, None)

for row in reader:
    if len(row) == 4:
        order_id, product, quantity, price = row
        print(f"{product}\t{quantity}")