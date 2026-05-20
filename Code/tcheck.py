import pandas as pd
import scipy.stats as stats

# 读取数据文件
data = pd.read_csv("D:/thesis/fdata/new2/2used.csv")

# 提取第三列和第四列数据
group1 = data.iloc[:, 2]
group2 = data.iloc[:, 3]

# 进行t检验
t_statistic, p_value = stats.ttest_ind(group1, group2)

# 输出结果
print("t统计量为：", t_statistic)
print("p值为：", p_value)
