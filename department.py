import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("C:\pythonfordataanalytics\hospital patient data.xlsx")

dept = df["Department"].value_counts()

print(dept)

dept.plot(kind="pie", autopct='%1.1f%%')
plt.title("Patient Distribution by Department")
plt.show()