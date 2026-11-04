import numpy as np
patient_data = np.array([ [101, 45, 38.5, 100, 92], [102, 23, 36.8, 75, 98], [103, 67, 39.1, 110, 89], [104, 54, 37.0, 80, 96], [105, 34, 38.0, 95, 93], [106, 72, 36.5, 70, 97], ], dtype=float)

print(patient_data.shape)
print(patient_data.ndim)
print(patient_data.size)
print(patient_data.dtype)

ids=patient_data[:,0].astype(int)
features=patient_data[:,1:]

ages=patient_data[:,1]
temp=patient_data[:,2]
heart_rate=patient_data[:,3]
oxygen=patient_data[:,4]


avg_age=np.average(ages)
avg_temp=np.average(temp)
avg_heart_rate=np.average(heart_rate)
avg_oxygen=np.average(oxygen)

mean_age=np.mean(ages)
mean_temp=np.mean(temp)
mean_heart_rate=np.mean(heart_rate)
mean_oxygen=np.mean(oxygen)

feature_min=features.min(axis=0)
feature_range=features.max(axis=0)-feature_min
normalized_features=(features-feature_min)/feature_range

print("normalized features: x",normalized_features)

normalized_age=(ages - ages.min())/(ages.max()-ages.min())
normalized_temp=(temp-temp.min())/(temp.max()-temp.min())
normalized_heart_rate=(heart_rate-heart_rate.min())/(heart_rate.max()-heart_rate.min())
normalized_oxygen=(oxygen-oxygen.min())/(oxygen.max()-oxygen.min())

print(f"normalized ages: {normalized_age}")
print(f"normalized temperatures: {normalized_temp}")
print(f"normalized heart rates: {normalized_heart_rate}")
print(f"normalized oxygen: {normalized_oxygen}")

selected_patients=patient_data[ (ages>60) & (temp>38) & (oxygen<94)]
print(f"Selected : \n{selected_patients}")

high_risk=(
    (temp>38) & (oxygen<94) 
    
)

print(f"High risk patients: \n{high_risk}")

print(f"High risk ids: {ids[high_risk]}")
print(f"HIgh risk count: {np.count_nonzero(high_risk)}")



