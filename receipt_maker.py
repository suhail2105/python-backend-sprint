import random
menu = {"espresso": 120, "latte": 180, "sandwich": 220, "cookie": 90, "milk-shake": 80}
print("--------MENU--------")
for value,price in menu.items():
    print(f"{value:15}: ₹{price:.2f}")
print()

items = []

promo_codes = {"SAVE10": 10, "FIRST01": 25, "LIFEOFF": 20, "NEWCUST": 30, "LETSGO15": 15}
name = input("Enter your name: ").strip().title()

while True:
    item = input("Add your item or input 'done': ").strip().lower()
    if(item == 'done'):
        break
    elif item in menu:
        items.append(item)
        print(f"{item} has been added")
    else:
        print(f"'{item}' is not in the menu, {item} skipped")

promo = input("Promo code (or Enter to skip): ").strip().upper()
note = input("Note (or Enter to skip): ").strip()
print()

if not items:
    print("No items ordered. Receipt not generated.")
    raise SystemExit
if promo in promo_codes:
    discount_pct = promo_codes[promo]
else:
    discount_pct = 0
    if promo:
        print(f"Invalid promo code '{promo}' ignored.")
print("========================================")
num = random.randint(1,5000)
print(f"Receipt: ORD-{num:04d}")
print(f"Name: {name}")
print("----------------------------------------")
print("Item:")
total = 0
for x in items:
    print(f"{x:15}-{menu[x]}")
    total += menu[x]
print("----------------------------------------")
print(f"Subtotal = ₹{total:.2f}")
tax = total * (5/100)
print(f"Tax(5%) = ₹{tax:.2f}")
discount = (total * discount_pct) / 100
if discount_pct > 0:
    print(f"Discount ({discount_pct}%) = -₹{discount:.2f}")
final_total = total + tax - discount
extras = []
if discount_pct > 0:
    extras.append(f"promo='{promo}'")
if note:
    extras.append(f"note='{note}'")
print(f"Total    = ₹{final_total:.2f}")
if extras:
    print(f"Extras   : {', '.join(extras)}")
print("========================================")