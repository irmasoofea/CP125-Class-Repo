# Lab 02 Exercise 2: Kedai Order

# Order 1
def calculate_discount(price, quantity):
    total = price * quantity
    return total
distance_km = 8

def calculate_after_discount(total):
    if total >= 200:
        discount = total * 0.15
    elif total >= 100:
        discount = total * 0.10
    elif total >= 50:
        discount = total * 0.05

    else:
        discount = 0
        return discount
    
    if discount >= 80:
        delivery_fee = 0
    elif distance_km <= 5:
        delivery_fee = 5
    else:
        delivery_fee = 5 + (distance_km - 5) * 1.50
        after_discount = discount + delivery_fee
        return after_discount

# Order 2
item_price2 = 35.00
quantity2 = 3
distance_km2 = 8

subtotal2 = item_price2 * quantity2

if subtotal2 >= 200:
    discount2 = subtotal2 * 0.15
elif subtotal2 >= 100:
    discount2 = subtotal2 * 0.10
elif subtotal2 >= 50:
    discount2 = subtotal2 * 0.05
else:
    discount2 = 0
after_discount2 = subtotal2 - discount2

if after_discount2 >= 80:
    delivery_fee2 = 0
elif distance_km2 <= 5:
    delivery_fee2 = 5
else:
    delivery_fee2 = 5 + (distance_km2 - 5) * 1.50

total2 = after_discount2 + delivery_fee2
print(f"Order 2: RM{total2:.2f}")

# Order 3
item_price3 = 18.90
quantity3 = 12
distance_km3 = 6

subtotal3 = item_price3 * quantity3

if subtotal3 >= 200:
    discount3 = subtotal3 * 0.15
elif subtotal3 >= 100:
    discount3 = subtotal3 * 0.10
elif subtotal3 >= 50:
    discount3 = subtotal3 * 0.05
else:
    discount3 = 0
after_discount3 = subtotal3 - discount3

if after_discount3 >= 80:
    delivery_fee3 = 0
elif distance_km3 <= 5:
    delivery_fee3 = 5
else:
    delivery_fee3 = 5 + (distance_km3 - 5) * 1.50

total3 = after_discount3 + delivery_fee3
print(f"Order 3: RM{total3:.2f}")
