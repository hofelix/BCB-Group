import pandas as pd
import numpy as np

# Load data from XLSX file
data = pd.read_excel('C:/Users/USER/Desktop/Yang/921.xlsx')



# Extract time, x-direction acceleration, and y-direction acceleration from data
time = data.iloc[:,0].values
acc_x = data.iloc[:,1].values
acc_y = data.iloc[:,2].values

# Convert gal to m/s^2 (1 gal = 0.01 m/s^2)
acc_x = acc_x * 0.01
acc_y = acc_y * 0.01

# Calculate the energy of the seismic wave in the x- and y-directions
vel_x = np.cumsum(acc_x) * (time[1] - time[0])
vel_y = np.cumsum(acc_y) * (time[1] - time[0])
energy_x = np.sum(vel_x ** 2)
energy_y = np.sum(vel_y ** 2)

# Calculate the total energy of the seismic wave
total_energy = energy_x + energy_y

# Calculate the Richter scale of the seismic wave
richter_scale = (np.log10(total_energy) * 1.5) - 2.9

# Calculate the time duration of the seismic wave
time_duration = time[-1] - time[0]

print("Total energy of seismic wave: {:.2f} joules".format(total_energy))
print("Richter scale of seismic wave: {:.2f}".format(richter_scale))
print("Time duration of seismic wave: {:.2f} seconds".format(time_duration))
