import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("C:\pythonfordataanalytics\hospital patient data.xlsx")

bins = [0,18,35,50,70,100]
labels = ['0-18','19-35','36-50','51-70','70+']

df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)

age_group = df['Age_Group'].value_counts()

age_group.plot(kind='bar')
plt.title("Patients by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Patients")
plt.show()