import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("C:\pythonfordataanalytics\hospital patient data.xlsx")

gender_count = df['Gender'].value_counts()

print(gender_count)

gender_count.plot(kind='bar')
plt.title("Patient Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Patients")
plt.show()