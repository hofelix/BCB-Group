import numpy as np
import math
import os

in_path = "D:/CLEAR/ZLO/"
out_path = "D:/CLEAR/ZLX/"
dirs = os.listdir(in_path)


for file in dirs:
    input_path = in_path + file
    output_path = out_path + file
    input_txt = np.genfromtxt(input_path, delimiter=",")
    print(file)
    mean_data = np.mean(input_txt)
    std_data = np.std(input_txt)
    #print(mean_data,std_data)
    std_num = (input_txt-mean_data)/std_data
    max_std_num = max(std_num)
    min_std_num = min(std_num)
    standard_num = (std_num-min_std_num)/(max_std_num-min_std_num)
    np.savetxt(output_path, standard_num, delimiter=',')
