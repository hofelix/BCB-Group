import os
import pandas as pd

# 設定原始資料夾和目標資料夾路徑
source_folder_path = "G:/DATA/5/0.9/"
target_folder_path = "G:/12F/"

# 遍歷原始資料夾內的所有CSV檔案
for filename in os.listdir(source_folder_path):
    if filename.endswith(".csv"):
        # 讀取CSV檔案
        filepath = os.path.join(source_folder_path, filename)
        df = pd.read_csv(filepath)

        # 選取第4行與第11至第310行，以及所有的列
        df_processed = df.iloc[3:311, :]

        # 將處理後的檔案存入目標資料夾
        new_filename = "0.9-" + filename
        new_filepath = os.path.join(target_folder_path, new_filename)
        df_processed.to_csv(new_filepath, index=False)
