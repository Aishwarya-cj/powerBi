# Calculate average temperature
avg_temp = data['Temperature'].mean()

# Mark anomaly if temperature is 20% higher than average
data['Anomaly'] = data['Temperature'].apply(
    lambda x: 1 if x > avg_temp * 1.2 else 0
)

print(data[['Timestamp','MachineID','Temperature','Anomaly']].head())