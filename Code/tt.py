import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

# Load the CSV files into pandas dataframes
df1 = pd.read_csv('D:/CLEAR/wholeO/2-6-5.csv', usecols=[1, 2, 3])
df2 = pd.read_csv('D:/CLEAR/wholeX/2-6-5.csv', usecols=[1, 2, 3])

# Assign column names to each dataframe
df1.columns = ['x', 'y', 'z']
df2.columns = ['x', 'y', 'z']

# Create a 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot the points from the first CSV file in red
ax.scatter(df1['x'], df1['y'], df1['z'], c='r')

# Plot the points from the second CSV file in blue
ax.scatter(df2['x'], df2['y'], df2['z'], c='b')

# Set labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.title('3D Locations of Points')

# Show the plot
plt.show()
