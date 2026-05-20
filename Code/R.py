import csv
import random

# define the ranges for each column
col1_range = [0.1, 2.0]
col2_range = [0, 15]
col3_range = [6, 500]

# create a list to hold the data rows
data = []

# add a header row
data.append(['Column 1', 'Column 2', 'Column 3'])

# generate 100 random data rows
for i in range(120):
    # generate random values for each column
    col1 = round(random.uniform(col1_range[0], col1_range[1]), 2)
    col2 = round(random.uniform(col2_range[0], col2_range[1]), 2)
    col3 = random.randint(col3_range[0], col3_range[1])

    # add the row to the data list
    data.append([col1, col2, col3])

# write the data to a CSV file
try:
    with open('D:/random.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(data)
except Exception as e:
    print(f"Error writing to file: {e}")
