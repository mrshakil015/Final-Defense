import csv
import os

signal_value = {
    'P': [44, 47, 43, 50, 46],
    'Q': [32, 34, 31, 35, 33],
    'R': [80, 86, 78, 90, 84],
    'S': [28, 30, 27, 34, 32],
    'T': [40, 43, 39, 46, 43]
}
print(type(signal_value))
# Path to the static/data directory
static_data_path = 'static/data'
csv_file_path = os.path.join(static_data_path, 'signal_data.csv')

# Create the directory if it doesn't exist
os.makedirs(static_data_path, exist_ok=True)

with open(csv_file_path, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    
    # Write the header
    writer.writerow(signal_value.keys())
    
    # Write the data
    rows = zip(*signal_value.values())
    writer.writerows(rows)

print(f"Data has been saved to {csv_file_path}")
