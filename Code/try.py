import os
import csv
import io

from io import StringIO

# Define input and output directories
input_dir = 'D:/CLEAR/whole/'
output_dir = 'D:/CLEAR/fdata/12/'

# Open the CSV file with row numbers
with open('D:/thesis/floors/12F.csv', 'r') as row_file:
    row_reader = csv.reader(row_file)
    # Get a list of the row numbers
    row_numbers = [int(row[0]) for row in row_reader]

# Loop through all CSV files in the input directory and its subdirectories
for root, dirs, files in os.walk(input_dir):
    for filename in files:
        if filename.endswith('.csv'):
            print(filename)
            # Open the original CSV file
            with open(os.path.join(root, filename), 'rb') as original_file:
                # Read the file as bytes and remove any null bytes
                file_content = original_file.read().replace(b'\x00', b'')
                # Decode the remaining bytes as a string
                content_string = file_content.decode('utf-8', errors='ignore')
                # Create a StringIO object to read the string as a file
                content_file = io.StringIO(content_string)
                original_reader = csv.reader(content_file)
                # Create a new CSV file for the extracted rows
                output_filename = os.path.join(output_dir, os.path.basename(root) + '' + filename)
                with open(output_filename, 'w', newline='', encoding='utf-8') as extracted_file:
                    extracted_writer = csv.writer(extracted_file)
                    # Loop through the original CSV file, keeping track of the row number
                    for row_number, row in enumerate(original_reader):
                        # If the row number is in the list of row numbers to extract
                        if row_number + 1 in row_numbers:
                            # Write the row to the new CSV file
                            extracted_writer.writerow(row)
