import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("machine_data.csv")

# Convert timestamp to datetime
data['Timestamp'] = pd.to_datetime(data['Timestamp'])

# Sort data
data = data.sort_values(by="Timestamp")

# Filter specific plant and machine
plant_filter = "Plant1"
machine_filter = "M101"

filtered_data = data[(data['Plant'] == plant_filter) & 
                     (data['MachineID'] == machine_filter)]

# Plot temperature trend
plt.figure(figsize=(10,5))
plt.plot(filtered_data['Timestamp'], filtered_data['Temperature'])

plt.title("Temperature Trend for Machine")
plt.xlabel("Time")
plt.ylabel("Temperature")
plt.xticks(rotation=45)

plt.show()