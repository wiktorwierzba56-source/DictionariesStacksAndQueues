import json
import os

# Path to the JSON file
file_path = 'voting.json'

# Step 1: Read the contents of the JSON file (if it exists)
if os.path.exists(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        votes = json.load(file)
else:
    votes = {}  # If file doesn't exist, start with an empty dictionary

# Step 2: Vote for a person
person_name = input('Name of the person you are voting for: ').strip()

# Increment vote count or add new person
if person_name in votes:
    votes[person_name] += 1
else:
    votes[person_name] = 1

# Step 3: Save voting data back to JSON file
with open(file_path, 'w', encoding='utf-8') as file:
    json.dump(votes, file, indent=4, ensure_ascii=False)

print(f"Thank you! {person_name} now has {votes[person_name]} vote(s).")
