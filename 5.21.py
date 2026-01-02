import json

# Create a dictionary describing a favorite movie
favorite = {
    "title": "Inception",
    "director": "Christopher Nolan",
    "release_year": 2010,
    "genre": ["Sci-Fi", "Action", "Thriller"],
    "main_cast": ["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Elliot Page"],
    "rating": 8.8
}

# Specify the output file
file_name = "favourite.json"

# Write the dictionary to the JSON file
with open(file_name, 'w', encoding='utf-8') as file:
    json.dump(favorite, file, indent=4, ensure_ascii=False)

print(f"Data has been written to {file_name}")
