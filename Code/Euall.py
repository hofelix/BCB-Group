import os
import numpy as np
import csv

# Set the path to the folder containing all the CSV files
csv_folder = 'G:/whole/'

# Create a new directory for the output files
output_folder = os.path.join(csv_folder, 'G:/new/')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Loop through all the CSV files in the folder
csv_files = sorted([f for f in os.listdir(csv_folder) if f.endswith('.csv')])
num_files = len(csv_files)

# Define a function to calculate Euclidean distance between two vectors
def euclidean_distance(x, y):
    return np.sqrt(np.sum((x - y) ** 2))

# Loop through all pairs of CSV files
for i in range(num_files):
    # Load the ith CSV file into a NumPy array
    file_i = csv_files[i]
    file_i_path = os.path.join(csv_folder, file_i)
    data_i = np.loadtxt(file_i_path, delimiter=',', skiprows=1, usecols=(1, 2, 3))

    # Initialize an empty distance vector
    dist_vec = np.zeros(num_files, dtype=object)

    # Loop through all the remaining CSV files
    for j in range(i+1, num_files):
        # Load the jth CSV file into a NumPy array
        file_j = csv_files[j]
        file_j_path = os.path.join(csv_folder, file_j)
        data_j = np.loadtxt(file_j_path, delimiter=',', skiprows=1, usecols=(1, 2, 3))

        # Calculate the Euclidean distance between each pair of rows in the two arrays
        dist = np.zeros(data_i.shape[0])
        for k in range(data_i.shape[0]):
            for l in range(data_j.shape[0]):
                dist[k] += euclidean_distance(data_i[k], data_j[l])

        # Calculate the average distance
        avg_dist = np.mean(dist)

        # Add the average distance and file names to the distance vector
        dist_vec[j] = (avg_dist, file_j)

    # Save the distance vector to a new CSV file in the output folder
    output_file = file_i
    output_path = os.path.join(output_folder, output_file)
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        header_row = ['Distance to other files'] + csv_files
        writer.writerow(header_row)

        data_row = [file_i] + [''] * num_files
        for j in range(i+1, num_files):
            avg_dist, file_j = dist_vec[j]
            data_row[csv_files.index(file_j) + 1] = f"{file_i}, {file_j}: {avg_dist:.2f}"
        writer.writerow(data_row)
