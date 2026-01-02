import json

# Initialize empty dictionary
product = {}

# --- Read product data from keyboard ---
product["name"] = input("Enter product name: ").strip()

# Read price and convert to float
while True:
    try:
        product["price"] = round(float(input("Enter product price: ")), 2)
        break
    except ValueError:
        print("Invalid price. Please enter a number.")

# Read paid status and convert to boolean
while True:
    paid_input = input("Has the product been paid for? (yes/no): ").strip().lower()
    if paid_input == "yes":
        product["paid"] = True
        break
    elif paid_input == "no":
        product["paid"] = False
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")

# --- Save product data to JSON file ---
with open("product.json", "w", encoding="utf-8") as file:
    json.dump(product, file, indent=4, ensure_ascii=False)

print("Product data has been saved to product.json")
