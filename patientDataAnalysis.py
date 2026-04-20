import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("patient.csv")
print(df.head())

disease_count = df["disease"].value_counts()
print(disease_count)

print("Average Cost:", df["treatment_cost"].mean())

doctor_count = df["doctor"].value_counts()
print(doctor_count)

disease_count.plot(kind='pie', autopct='%1.1f%%')
plt.title("Disease Distribution")
plt.ylabel("")
plt.show()
doctor_count.plot(kind='bar')
plt.title("Doctor Workload")
plt.xlabel("Doctor")
plt.ylabel("Number of Patients")
plt.show()