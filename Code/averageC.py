import pandas as pd
import numpy as np
import os
mean_df_array = []
file_name = []
path ="D:/CLEAR/CO/"
dirs = os.listdir(path)
dirs = sorted(dirs)
for file in dirs:
    read_path = path+file
    #print (read_path)
    df = pd.read_csv(read_path,header = None)
    mean_df = df[0].mean()
    file_name.append(file)
    mean_df_array.append(mean_df)
data = {'file_name': file_name,
        'average': mean_df_array}
data_df = pd.DataFrame(data)
data_df.to_csv("D:/CLEAR/CO.csv")
