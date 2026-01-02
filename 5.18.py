import json

# Open the JSON file in read mode
with open('dogs.json', 'r', encoding='utf-8') as file:
    dogs = json.load(file)

# Print information about dogs younger than 5 years
print("Dogs younger than 5 years:\n")
for dog in dogs:
    if dog.get("age", 0) < 5:
        for key, value in dog.items():
            print(f"{key} : {value}")
        print()  # Blank line between dogs