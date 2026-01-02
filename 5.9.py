import csv

# Step 1: Read province codes and names from province.csv
province_dict = {}  # Key: code letter, Value: province name
with open('province.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        # Assuming CSV format: code,province_name
        code, name = row
        province_dict[code.strip().upper()] = name.strip()

# Step 2: Initialize a dictionary to count vehicles per province
vehicle_count = {name: 0 for name in province_dict.values()}

# Step 3: Read vehicle registrations from vehicle.txt and count per province
with open('vehicle.txt', 'r', encoding='utf-8') as f:
    for line in f:
        reg_number = line.strip().upper()
        if reg_number:  # ignore empty lines
            first_letter = reg_number[0]
            if first_letter in province_dict:
                province_name = province_dict[first_letter]
                vehicle_count[province_name] += 1

# Step 4: Print the results
for province, count in vehicle_count.items():
    print(f"{province}: {count}")
