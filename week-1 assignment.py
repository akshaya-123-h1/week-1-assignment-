# Shop Receipt Generator
# Taking input for Item 1
name1 = input("Enter item 1 name: ")
price1 = float(input("Enter item 1 price: "))
qty1 = int(input("Enter item 1 quantity: "))
# Taking input for Item 2
name2 = input("Enter item 2 name: ")
price2 = float(input("Enter item 2 price: "))
qty2 = int(input("Enter item 2 quantity: "))
# Taking input for Item 3
name3 = input("Enter item 3 name: ")
price3 = float(input("Enter item 3 price: "))
qty3 = int(input("Enter item 3 quantity: "))

#calculations
# Calculating line totals
total1 = price1 * qty1
total2 = price2 * qty2
total3 = price3 * qty3

# Calculating subtotal
subtotal = total1 + total2 + total3

# Calculating discount (10%)
discount = subtotal * 0.10

# Calculating amount after discount
after_discount = subtotal - discount

# Calculating GST (18%)
gst = after_discount * 0.18

# Calculating grand total
grand_total = after_discount + gst

# Printing item details
print("\nItem 1 name:", name1)
print("Item 1 price:", price1)
print("Item 1 quantity:", qty1)

print("Item 2 name:", name2)
print("Item 2 price:", price2)
print("Item 2 quantity:", qty2)

print("Item 3 name:", name3)
print("Item 3 price:", price3)
print("Item 3 quantity:", qty3)

# Printing shop receipt
print()
print("=" * 40)
print(f"{'SHOP RECEIPT':^40}")
print("=" * 40)

# Printing column headings
print(f"{'Item':<14}{'Price':>8}{'Qty':>6}{'Total':>10}")
print("-" * 40)

# Printing item details
print(f"{name1[:14]:<14}{price1:>8.2f}{qty1:>6}{total1:>10.2f}")
print(f"{name2[:14]:<14}{price2:>8.2f}{qty2:>6}{total2:>10.2f}")
print(f"{name3[:14]:<14}{price3:>8.2f}{qty3:>6}{total3:>10.2f}")

print("-" * 40)

# Printing calculations
print(f"{'Subtotal':<28}{subtotal:>10.2f}")
print(f"{'Discount (10%)':<28}{-discount:>10.2f}")
print(f"{'After discount':<28}{after_discount:>10.2f}")
print(f"{'GST (18%)':<28}{gst:>10.2f}")

print("=" * 40)
print(f"{'GRAND TOTAL':<28}{grand_total:>10.2f}")
print("=" * 40)


