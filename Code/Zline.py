import csv
import math
import statistics

filename = "D:/thesis/fdata/new1/1used.csv" # 設定CSV檔案的路徑和檔名

# 計算回歸線的斜率和截距
def calculate_regression_line(x, y):
    n = len(x)
    sum_x = sum(x)
    sum_y = sum(y)
    sum_xy = sum([x[i]*y[i] for i in range(n)])
    sum_x2 = sum([x[i]**2 for i in range(n)])
    slope = (n*sum_xy - sum_x*sum_y) / (n*sum_x2 - sum_x**2)
    intercept = (sum_y - slope*sum_x) / n
    return slope, intercept

# 計算資料點與回歸線之間的距離
def calculate_distance(x, y, slope, intercept):
    return abs(y - slope*x - intercept) / math.sqrt(1 + slope**2)

# 讀取CSV檔案
with open(filename, 'r') as csvfile:
    csvreader = csv.reader(csvfile)
    next(csvreader) # 跳過第一列

    # 讀取每一列資料，計算距離和Z分數
    x_values = []
    y_values = []
    data = []
    for row in csvreader:
        #id = row[0] # 編號
        #name = row[1] # 名字
        x = float(row[2]) # X座標
        y = float(row[3]) # Y座標
        x_values.append(x)
        y_values.append(y)

        # 儲存資料
        data.append({ 'x': x, 'y': y})

    # 計算回歸線的斜率和截距
    slope, intercept = calculate_regression_line(x_values, y_values)

    # 計算每個資料點與回歸線之間的距離
    distances = []
    for d in data:
        distance = calculate_distance(d['x'], d['y'], slope, intercept)
        distances.append(distance)

    # 計算距離的平均值和標準差，並計算Z分數
    mean_distance = statistics.mean(distances)
    std_distance = statistics.stdev(distances)
    zscores = [(d - mean_distance) / std_distance for d in distances]

    # 找出距離平均值相差一個標準差以上的資料點
# 初始化計數器
count = 0

# 找出距離平均值相差一個標準差以上的資料點
for i, d in enumerate(data):
    if abs(zscores[i]) < 1:
        #print(" X: {}, Y: {}, Distance: {}, Z-score: {}".format( d['x'], d['y'], distances[i], zscores[i]))
        count += 1

print("Total number of data points beyond one standard deviation: ", count)
print("Total percentage of data points beyond one standard deviation: ", count/852)
