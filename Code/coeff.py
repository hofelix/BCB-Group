import os
import csv
import numpy as np

# 設定資料夾路徑
folder_A = 'D:/CLEAR/seismic/clarity/7selfO/'
folder_B = 'D:/CLEAR/seismic/clarity/7selfX/'

# 創建一個儲存相關係數的列表
corr_coeffs = []

# 迭代讀取檔案，計算相關係數
for filename in os.listdir(folder_A):
    # 讀取 X 軸資料
    data_A = np.loadtxt(os.path.join(folder_A, filename), delimiter=',')
    x = data_A


    # 讀取 Y 軸資料
    data_B = np.loadtxt(os.path.join(folder_B, filename), delimiter=',')
    y = data_B


    # 計算相關係數
    corr_coef = np.corrcoef(x, y)[0,1]
    corr_coeffs.append([filename, corr_coef])

# 將相關係數寫入CSV檔案
with open('D:/CLEAR/7corr_coeffs.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Filename', 'Correlation Coefficient'])
    for row in corr_coeffs:
        writer.writerow([row[0], round(row[1], 4)])
