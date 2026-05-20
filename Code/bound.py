import math
import csv

def count_points(file_path):
    # Define the upper and lower bounds as functions of x
    lower_bound = lambda x: 1*x - 1.2
    upper_bound = lambda x: 1.23*x +1.8

    # Load the data from the CSV file
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        # skip first row
        next(reader)
        # skip second row
        next(reader)
        data = []
        out_of_range = []
        for row in reader:
            try:
                x = float(row[0])
                y = float(row[1])
                if y >= lower_bound(x) and y <= upper_bound(x):
                    data.append((x, y))
                else:
                    out_of_range.append((x, y))
            except IndexError:
                continue

    # Calculate the percentage of points within the bounds
    percent_in_bounds = len(data) / 82 * 100

    # Return the results as a tuple
    return len(data), percent_in_bounds, len(out_of_range), out_of_range

# Call the count_points function with the path to your CSV file
num_points_in_bounds, percent_in_bounds, num_points_outside_bounds, out_of_range = count_points("D:/thesis/fdata/RLO.csv")
#print(f"{num_points_in_bounds} points are within the bounds ({percent_in_bounds:.2f}%).")
print(f"{num_points_outside_bounds} points are outside the bounds.")
if out_of_range:
    print("The following points are outside the bounds:")
    for x, y in out_of_range:
        print(f"({x:.2f}, {y:.2f})")
else:
    print("All points are within the bounds.")
