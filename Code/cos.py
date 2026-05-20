import numpy as np
import math
import os

# 指定比對的csv檔案路徑
ref_path = "D:/CLEAR/wholeX/2-total.csv"

# 讀取指定比對檔案
ref_input = np.genfromtxt(ref_path, delimiter=",")
ref_angles = ref_input[:, 4:7]

# 計算夾角
def cos_angle(theta1, theta2):
    r1 = R(theta1)[:, 2]
    r2 = R(theta2)[:, 2]
    return np.dot(r1, r2) / np.sqrt(np.dot(r1, r1) * np.dot(r2, r2))

# 旋轉矩陣
def R(theta):
    R_x = np.array([[1, 0, 0],
                    [0, math.cos(theta[0]), -math.sin(theta[0])],
                    [0, math.sin(theta[0]), math.cos(theta[0])]
                    ])

    R_y = np.array([[math.cos(theta[1]), 0, math.sin(theta[1])],
                    [0, 1, 0],
                    [-math.sin(theta[1]), 0, math.cos(theta[1])]
                    ])

    R_z = np.array([[math.cos(theta[2]), -math.sin(theta[2]), 0],
                    [math.sin(theta[2]), math.cos(theta[2]), 0],
                    [0, 0, 1]
                    ])

    R = np.dot(R_z, np.dot(R_y, R_x))
    return R

# 讀取每個構件的csv檔案，並計算與指定比對檔案之夾角
in_path = "D:/CLEAR/wholeX/"
out_path = "D:/CLEAR/CX/"
dirs = os.listdir(in_path)

for file in dirs:
    #print(f"Processing file: {file}")
    input1 = np.genfromtxt(in_path + file, delimiter=",")
    d1 = input1[:, 4:7]
    cos_diffs = []
    for i in range(len(d1)):
        theta = d1[i]
        ref_theta = ref_angles[i]
        cos_diff = abs(cos_angle(theta, ref_theta))  # 計算餘弦值的差異
        cos_diffs.append(cos_diff)

    # 將差異存成csv檔案
    cos_diffs = np.array(cos_diffs)
    mean_cos_diffs = np.mean(cos_diffs)
    if mean_cos_diffs != 1:
        out_file = out_path + file[:-4] + ".csv"  # 輸出檔案名稱
        np.savetxt(out_file, cos_diffs, delimiter=',')
