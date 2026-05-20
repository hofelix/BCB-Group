import os
import pandas as pd
import numpy as np

def zscore_normalize(column):
    std = np.std(column)
    if std == 0:
        std = 1e-8
    zscore = (column - np.mean(column)) / std
    return -1 * zscore


# 指定要讀取的資料夾路徑
read_dir = "D:/CLEAR/seismic/clarity/4LO/"

# 指定要儲存的資料夾路徑
save_dir = "D:/CLEAR/ZLO/"

# 如果儲存資料夾不存在，則建立它
if not os.path.exists(save_dir):
    os.makedirs(save_dir)

# 取得指定資料夾內的所有 CSV 檔案路徑
csv_paths = [os.path.join(read_dir, file) for file in os.listdir(read_dir) if file.endswith(".csv")]

# 讀取每個 CSV 檔案，進行 Z 分數化，並儲存結果到指定資料夾中
for csv_path in csv_paths:
    # 使用 pandas 載入 CSV 檔案
    data_frame = pd.read_csv(csv_path)
    # 取出第一列
    data = data_frame.values[0]

    # 進行 Z 分數化
    zscore_data = zscore_normalize(data)

    # 將結果轉換為 DataFrame 物件，並將欄位名稱設為 "zscore"
    result = pd.DataFrame(zscore_data.reshape(1, -1), columns=["zscore"])

    # 取得要儲存的檔案路徑
    file_name = os.path.basename(csv_path)
    save_path = os.path.join(save_dir, file_name)

    # 將結果寫入 CSV 檔案中
    result.to_csv(save_path, index=False)
