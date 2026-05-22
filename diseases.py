import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("C:\pythonfordataanalytics\hospital patient data.xlsx")

# Disease count
disease_count = df["Disease"].value_counts()

print(disease_count)

# Chart
disease_count.plot(kind="bar")
plt.title("Most Common Diseases")
plt.xlabel("Disease")
plt.ylabel("Number of Patients")
plt.show()