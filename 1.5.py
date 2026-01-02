countries = [
    {"name": "Poland", "population": 38000000},
    {"name": "Germany", "population": 83100000},
    {"name": "France", "population": 67000000},
    {"name": "Italy", "population": 60000000},
    {"name": "Spain", "population": 47000000}
]

print("COUNTRY\tPOPULATION")
for country in countries:
    print(f"{country['name']}\t{country['population']}")