import csv
import os
import shutil

# 定義來源CSV檔案名稱和檔案路徑、來源和目標資料夾路徑
csv_filename = '6.csv'
csv_filepath = 'D:/CLEAR/seismic/clarity/' + csv_filename
source_folder = 'D:/CLEAR/LX/'
destination_folder = 'D:/CLEAR/seismic/clarity/6LX/'


# 讀取CSV檔案中的檔案名稱
with open(csv_filepath, 'r') as csvfile:
    csvreader = csv.reader(csvfile)
    next(csvreader)  # 跳過第一列
    for row in csvreader:
        filename = row[0]
        source_file_path = os.path.join(source_folder, filename)
        destination_file_path = os.path.join(destination_folder, filename)
        if os.path.exists(source_file_path):
            shutil.copyfile(source_file_path, destination_file_path)
            print(f'Copied {filename} from {source_folder} to {destination_folder}.')
        else:
            print(f'{filename} not found in {source_folder}.')
