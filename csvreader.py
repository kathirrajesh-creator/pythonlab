import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("")
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

#bar

x=df.groupby('Name')['Math'].mean()
x.plot.bar(ax=axes[0],figsize=(10, 6),color = 'red', title = 'Average Math Score by Student')
#plt.xlabel("Student Name")
#plt.ylabel("Math Score")
axes[0].set_xlabel("Student Name")
axes[0].set_ylabel("Math Score")

#pie
distribution=df.groupby('Name')['Math'].mean()
distribution.plot(
    kind='pie',
    ax=axes[1],
    autopct='%1.1f%%',
    startangle=140,
    title='Maths Score Share (All Subjects)')

print(df.describe())           # mean, std, min, max, quartiles per subject
print(df.info())               # data types, missing values
print(df.isnull().sum())       # count missing values

#plt
#plt.tight_layout()
#plt.show()

#Line chart of each student’s performance across subjects
df.set_index('Name').plot(kind='line', marker='o', figsize=(10,6), title='Scores Across Subjects')
plt.ylabel("Score")
plt.show()

#Histogram of score distribution
df['Math'].plot(kind='hist', bins=10, figsize=(7,5), title='Math Score Distribution')
plt.xlabel("Math Score")
plt.show()



