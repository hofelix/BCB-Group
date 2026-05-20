import pandas as pd

# Read the input CSV file into a DataFrame
input_file = 'D:/thesis/fdata/new10/10CO.csv'
df = pd.read_csv(input_file)

# Convert the values in the third and fourth columns to floating-point numbers
df.iloc[:, 2:4] = df.iloc[:, 2:4].astype(float)

# Filter out the rows with values greater than 0.9
df = df.loc[(df.iloc[:, 2] < 0.6) & (df.iloc[:, 3] < 0.6)]

# Save the filtered DataFrame to a new CSV file
output_file = 'D:/thesis/fdata/new10/10used.csv'
df.to_csv(output_file, index=False)
