import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("C:\pythonfordataanalytics\hospital patient data.xlsx")

dept_cost = df.groupby('Department')['Treatment_Cost'].mean()

print(dept_cost)

dept_cost.plot(kind='bar')
plt.title("Average Treatment Cost by Department")
plt.xlabel("Department")
plt.ylabel("Average Cost")
plt.show()