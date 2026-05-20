import pandas as pd
import os

# 輸入資料夾路徑和輸出資料夾路徑
input_dir = 'D:/CLEAR/seismic/seed5/'
output_dir = 'D:/CLEAR/seismic/csvdele5/'

# 取得資料夾中所有CSV檔案的檔名列表
file_names = [f for f in os.listdir(input_dir) if f.endswith('.csv')]

# 針對每個CSV檔案進行資料剖析並儲存新檔案
for file_name in file_names:
    # 讀取CSV檔案
    file_path = os.path.join(input_dir, file_name)
    df = pd.read_csv(file_path, delimiter=';')

    # 執行資料剖析

    # 儲存新檔案
    new_file_path = os.path.join(output_dir, file_name)
    df.to_csv(new_file_path, index=False)
