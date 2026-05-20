import os
import pandas as pd

# 每個資料夾的權重
weights = {'LX1': 7/66, 'LX2': 29/66, 'LX3': 12/66, 'LX4': 4/66, 'LX5': 4/66, 'LX6': 3/66, 'LX7': 2/66, 'LX8': 1/66, 'LX9': 1/66, 'LX10': 1/66, 'LX11': 1/66, 'LX12': 1/66}

# 資料夾所在的根目錄路徑
root_folder = 'D:/thesis/fdata/FX/'

# 目標資料夾路徑
dst_folder = 'D:/thesis/fdata/FX/'

# 初始化結果 DataFrame
result = pd.DataFrame()

# 找出所有資料夾中的檔案數量
file_counts = {}
for folder_name in weights.keys():
    folder_path = os.path.join(root_folder, folder_name)
    file_counts[folder_name] = len(os.listdir(folder_path))

# 遍歷每個檔案，計算總和，乘上對應權重，並添加到結果 DataFrame 中
for idx in range(1040):
    file_sum = 0
    for folder_name in weights.keys():
        folder_path = os.path.join(root_folder, folder_name)
        csv_file_name = sorted(os.listdir(folder_path))[idx]
        csv_file_path = os.path.join(folder_path, csv_file_name)
        # 讀取 CSV 檔案，計算總和
        df = pd.read_csv(csv_file_path)
        file_sum += df.iloc[:, 0].sum() *(1/139)* weights[folder_name]
    # 將結果添加到結果 DataFrame 中
    new_df = pd.DataFrame({'File Name': [csv_file_name], 'Value': [file_sum]})
    result = pd.concat([result, new_df], ignore_index=True)

# 將結果 DataFrame 寫入新的 CSV 檔案
result.to_csv(os.path.join(dst_folder, 'FX.csv'), index=False)
