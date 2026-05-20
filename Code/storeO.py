import os
import pandas as pd

# 設定原始資料夾和目標資料夾路徑
source_folder_path = "F:/test/data/"
target_folder_path = "F:/test/dataO/"

# 遍歷原始資料夾內的所有CSV檔案
for filename in os.listdir(source_folder_path):

    if filename.endswith(".csv"):
        # 讀取CSV檔案
        filepath = os.path.join(source_folder_path, filename)
        df = pd.read_csv(filepath)
        print (filename)

        # 刪除含有字母O的列
        df = df[df.apply(lambda row: any('O' in str(col) for col in row), axis=1)]

        # 將處理後的檔案存入目標資料夾
        new_filename =  filename
        new_filepath = os.path.join(target_folder_path, new_filename)
        df.to_csv(new_filepath, index=False)
