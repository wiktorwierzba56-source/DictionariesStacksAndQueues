price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}

print("Products and prices before discount:")
for product, price in price_list.items():
    print(f"{product}: ${price:.2f}")

total_before = sum(price_list.values())
print(f"\nTotal value before discount: ${total_before:.2f}")

discounted_prices = {}
for product, price in price_list.items():
    discounted_price = round(price * 0.90, 2)
    discounted_prices[product] = discounted_price

print("\nProducts and prices after 10% discount:")
for product, price in discounted_prices.items():
    print(f"{product}: ${price:.2f}")

total_after = sum(discounted_prices.values())
print(f"\nTotal value after discount: ${total_after:.2f}")