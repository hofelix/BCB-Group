import csv

# 開啟CSV文件
with open('G:/DATA/0/2/total.csv', 'r') as csv_file:
    # 使用csv.reader讀取CSV文件
    csv_reader = csv.reader(csv_file)

    # 初始化符合條件的行數計數器和符合條件的行號列表
    valid_row_count = 0
    valid_row_numbers = []

    # 遍歷CSV文件的每一行
    for row_number, row in enumerate(csv_reader):
        # 如果是第四列，且元素是浮點數，且在0到4.2之間
        if len(row) >= 4 and row[3].replace('.', '').isdigit() and 33.3<= float(row[3]) <= 36.9:
            # 將符合條件的行數計數器加1
            valid_row_count += 1
            # 將符合條件的行號添加到列表中
            valid_row_numbers.append(row_number+1)

    # 輸出符合條件的行數
    print(f"符合條件的行數：{valid_row_count}")
    # 輸出符合條件的行號
    print(f"符合條件的行號：{valid_row_numbers}")

    # 將符合條件的行號寫入新的CSV文件中
    with open('D:/thesis/floors/10F.csv', 'w', newline='') as output_file:
        csv_writer = csv.writer(output_file)
        for row_number in valid_row_numbers:
            csv_writer.writerow([row_number])
