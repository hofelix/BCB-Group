import pandas as pd

# Load the CSV file into a pandas dataframe
df = pd.read_csv('D:/6LC.csv')

# Define the tolerance for the L and C values
l_tol = 0.16
c_tol = 0.1

# Define the input values for L and C
input_l = 16.68774
input_c = 0.69877



# Find rows where the L value is within the tolerance of the input L value
l_mask = (df['L'] >= input_l - l_tol) & (df['L'] <= input_l + l_tol)
matching_rows = df.loc[l_mask]

if matching_rows.empty:
    print(f"No rows match L value {input_l}")
else:
    print(f"Found {len(matching_rows)} rows matching L value {input_l}")
    print(matching_rows)

    # Find rows where the C value is within the tolerance of the input C value
    c_mask = (matching_rows['C'] >= input_c - c_tol) & (matching_rows['C'] <= input_c + c_tol)
    matching_rows = matching_rows.loc[c_mask]

    if matching_rows.empty:
        print(f"No rows match C value {input_c}")
    else:
        print(f"Found {len(matching_rows)} rows matching L and C values:")
        print(matching_rows)

        # Export the filename column of the matching rows to a new CSV file
        matching_rows['file_name'].to_csv('matching_files.csv', index=False, header=['filename'])
