import pandas as pd
import numpy as np
import os

# 輸入資料夾路徑和輸出資料夾路徑
input_dir = 'D:/CLEAR/seismic/csvdele/'
output_dir = 'D:/CLEAR/seismic/'

# 取得資料夾中所有CSV檔案的檔名列表
file_names = [f for f in os.listdir(input_dir) if f.endswith('.csv')]

# 計算加速度的函式
def calc_acceleration(df):
    # 取得時間、X位置和Y位置的資料
    time = df.iloc[:, 0].values
    x_pos = df.iloc[:, 1].values
    y_pos = df.iloc[:, 2].values

    # 計算X和Y方向上的加速度
    dt = np.diff(time)
    dx = np.diff(x_pos)
    dy = np.diff(y_pos)
    accel_x = np.divide(dx, np.square(dt))
    accel_y = np.divide(dy, np.square(dt))

    # 回傳加速度
    return accel_x, accel_y

# 儲存結果的DataFrame
result_df = pd.DataFrame(columns=['File Name', 'Max Acceleration'])

# 針對每個CSV檔案進行加速度計算並儲存最大值
for file_name in file_names:
    # 讀取CSV檔案
    file_path = os.path.join(input_dir, file_name)
    df = pd.read_csv(file_path)

    # 計算加速度
    accel_x, accel_y = calc_acceleration(df)

    # 取出加速度的最大值
    max_accel = max(abs(accel_x.max()), abs(accel_y.max()))

    # 將結果存入結果DataFrame
    result_df = result_df.append({'File Name': file_name, 'Max Acceleration': max_accel},
                                 ignore_index=True)

# 將結果DataFrame存入新的CSV檔案
result_file_path = os.path.join(output_dir, 'Acc.csv')
result_df.to_csv(result_file_path, index=False)
