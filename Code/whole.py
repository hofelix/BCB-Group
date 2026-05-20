import os

# Set the path to the top-level folder containing all the subfolders
top_folder = 'G:/DATA/'

# Set the path to the folder where you want to save the renamed CSV files
save_folder = 'G:/whole/'

# Loop through all the subfolders in the top-level folder
for root, dirs, files in os.walk(top_folder):
    # Loop through all the CSV files in each subfolder
    for file in files:
        if file.endswith('.csv'):
            # Get the name of the short folder containing the CSV file
            short_folder = os.path.basename(root)
            # Construct the new name of the CSV file with the short folder name
            new_name = short_folder + '-' + file
            # Set the full paths for the old and new files
            old_path = os.path.join(root, file)
            new_path = os.path.join(save_folder, new_name)
            # Rename the file and move it to the save folder
            os.rename(old_path, new_path)
