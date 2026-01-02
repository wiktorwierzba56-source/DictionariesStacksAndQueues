basic_data = {
    "name": "Barbara",
    "age": 21
}

advanced_data = {
    "status": "student",
    "married": False,
    "interest": ["reading", "swimming"]
}

# Merge dictionaries
person = {**basic_data, **advanced_data}

print("Person dictionary:", person)