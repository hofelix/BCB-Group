import os
import shutil

# 原始資料夾路徑
src_folder = 'F:/data/5/2/'

# 目標資料夾路徑
dst_folder = 'D:/rename5/'

# 遍歷資料夾中的所有檔案
for filename in os.listdir(src_folder):
    if filename.endswith('.csv'):
        # 讀取CSV檔案
        with open(os.path.join(src_folder, filename), 'r') as f:
            data = f.read()

        # 新檔案名稱
        parent_folder = os.path.basename(os.path.dirname(src_folder))
        new_filename = f"{parent_folder}-{filename}"

        # 寫入CSV檔案到目標資料夾
        with open(os.path.join(dst_folder, new_filename), 'w') as f:
            f.write(data)
