import csv

# Open the CSV file with row numbers
with open('D:/1F.csv', 'r') as row_file:
    row_reader = csv.reader(row_file)
    # Get a list of the row numbers
    row_numbers = [int(row[0]) for row in row_reader]

# Open the original CSV file
with open('original_file.csv', 'r') as original_file:
    original_reader = csv.reader(original_file)
    # Create a new CSV file for the extracted rows
    with open('extracted_rows.csv', 'w', newline='') as extracted_file:
        extracted_writer = csv.writer(extracted_file)
        # Loop through the original CSV file, keeping track of the row number
        for row_number, row in enumerate(original_reader):
            # If the row number is in the list of row numbers to extract
            if row_number + 1 in row_numbers:
                # Write the row to the new CSV file
                extracted_writer.writerow(row)
