import csv

# Open the CSV file and read in the data
with open('D:/0330out.csv', 'r') as f:
    reader = csv.reader(f)
    data = list(reader)

# Prompt the user to input a number
input_num = float(input("Enter a number: "))

# Find the row with the number in the first column closest to the input number
closest_row = min(data, key=lambda row: abs(float(row[0]) - input_num))

# Print out the corresponding number in the second column
print("The number in the second column closest to", input_num, "is", closest_row[1])
