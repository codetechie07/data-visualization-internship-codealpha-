import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("student-por.csv")

#chart1
data['studytime'].value_counts().head(10).plot(kind='bar')
plt.title("study time")
plt.show()

#chart2
sns.countplot(x='age', data=data)
plt.title("Age distribution of student")
plt.show()

#chart3
plt.hist(data['absences'])
plt.title("Distribution of adsences")
plt.show()

#chart4
plt.hist(data['health'])
plt.title("Distribution of health")
plt.show()