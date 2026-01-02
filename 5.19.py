import json

# --- Function to load reservations from JSON file ---
def load_reservations(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return json.load(file)

# --- Function to count total rooms ---
def count_rooms(reservations):
    return len(reservations)

# --- Function to count paid/unpaid reservations ---
def count_paid_unpaid(reservations):
    paid = sum(1 for r in reservations if r.get("paid", False))
    unpaid = sum(1 for r in reservations if not r.get("paid", False))
    return paid, unpaid

# --- Function to calculate total value of paid/unpaid reservations ---
def total_value(reservations):
    total_paid = sum(r.get("price", 0) for r in reservations if r.get("paid", False))
    total_unpaid = sum(r.get("price", 0) for r in reservations if not r.get("paid", False))
    return total_paid, total_unpaid

# --- Main program ---
def main():
    reservations = load_reservations("reservations.json")

    num_rooms = count_rooms(reservations)
    num_paid, num_unpaid = count_paid_unpaid(reservations)
    total_paid, total_unpaid = total_value(reservations)

    print(f"Number of rooms: {num_rooms}")
    print(f"Number of paid reservations: {num_paid}")
    print(f"Number of unpaid reservations: {num_unpaid}")
    print(f"Total value of paid reservations: {total_paid}")
    print(f"Total value of unpaid reservations: {total_unpaid}")

# Run the program
if __name__ == "__main__":
    main()
