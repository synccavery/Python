import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('tips')
df = df.dropna() #Drop rows with missing values
print(df.head())
print(df.info())

sns.barplot(x='day', hue='sex', data=df)
plt.title('Total bill by day per gender')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

sns.countplot(x='day', hue='sex', data=df)
plt.title('Count of tips bu day per gender')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

sns.boxplot(x='day',y='total_bill', data=df)
plt.title('Spread of total Bill per day')
plt.xlabel('Day')
plt.ylabel('Total Bill')
plt.show()

sns.stripplot(x='day',y='total_bill', data=df)
plt.title('Every Bill Amount Per Day')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

sns.swarmplot(x='day',y='total_bill', data=df)
plt.title('Total bill by day per gender')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

sns.jointplot(x='total_bill',y='tip', data=df)
plt.suptitle('Total Bill vs Tip Amount')
plt.show()
sns.jointplot(x='total_bill',y='tip', data=df, kind='kde')
plt.suptitle('Total Bill vs Tip Amount- KDE Joint Plot', y=1.02)
plt.show()

sns.pointplot(x='day',y='total_bill', hue='sex', data=df)
plt.title('Average total bill per day per gender')
plt.xlabel('Day')
plt.ylabel('Average Total Bill ($)')
plt.show()

sns.lmplot(x='total_bill',y='tip', data=df)
plt.title('Totalt Bill vs Tip Amount - Trend Line')
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip Amount($)')
plt.show()