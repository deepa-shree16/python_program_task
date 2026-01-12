def calculate_final_cost(items):
    subtotal = 0
    # Calculate subtotal after applying item-level discounts
    for price, discount_percent in items:
        item_cost = price - (price * discount_percent / 100)
        subtotal += item_cost
    
    # Apply additional discounts based on subtotal
    percentage_discount = 0
    fixed_discount = 0
    
    if subtotal > 500:
        percentage_discount = subtotal * 0.10   # 10% discount
    if subtotal > 1000:
        fixed_discount = 150                   # flat discount
    
    # Choose the larger discount
    discount = max(percentage_discount, fixed_discount)
    final_cost = subtotal - discount
    
    return int(final_cost)


# Input handling
n = int(input("Enter number of items: "))
items = [tuple(map(int, input("Enter price and discount%: ").split())) for _ in range(n)]

print("Final cost:", calculate_final_cost(items))