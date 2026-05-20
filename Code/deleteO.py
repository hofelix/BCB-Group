# import required libraries
import os
import pandas as pd

# set the paths for the source folder and target folder
source_folder_path = "F:/test/data/"
target_folder_path = "F:/test/dataX/"

# loop through all CSV files in the source folder
for filename in os.listdir(source_folder_path):
    # check if the file is a CSV file
    if filename.endswith(".csv"):
        # read the CSV file into a pandas DataFrame
        filepath = os.path.join(source_folder_path, filename)
        try:
            df = pd.read_csv(filepath)
        except UnicodeDecodeError:
            print(f"Error: could not read file '{filename}' due to encoding issues.")
            continue

        print(filename)
        # delete rows that contain the letter "O" in any of the columns
        df = df[~df.apply(lambda row: any('O' in str(col) for col in row), axis=1)]

        # write the processed DataFrame to a new CSV file in the target folder
        new_filename = filename
        new_filepath = os.path.join(target_folder_path, new_filename)
        df.to_csv(new_filepath, index=False)
