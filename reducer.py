import sys

current_product = None
total_quantity = 0

for line in sys.stdin:
    product, quantity = line.strip().split("\t")
    quantity = int(quantity)

    if current_product == product:
        total_quantity += quantity
    else:
        if current_product is not None:
            print(f"{current_product}\t{total_quantity}")

        current_product = product
        total_quantity = quantity

if current_product is not None:
    print(f"{current_product}\t{total_quantity}")