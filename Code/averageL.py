import pandas as pd
import numpy as np
import os
mean_df_array = []
file_name = []
path ="D:/CLEAR/LX/"
dirs = os.listdir(path)
dirs = sorted(dirs)  # 對資料夾內的檔案進行排序

for file in dirs:
    read_path = os.path.join(path, file)  # 使用os.path.join函式結合路徑和檔名
    #print (read_path)
    df = pd.read_csv(read_path, header=None)
    mean_df = df[0].mean()
    file_name.append(file)
    mean_df_array.append(mean_df)
data = {'file_name': file_name,
        'average': mean_df_array}
data_df = pd.DataFrame(data)
data_df.to_csv("D:\CLEAR\LX.csv", index=False)  # 將索引列寫入的功能取消掉
