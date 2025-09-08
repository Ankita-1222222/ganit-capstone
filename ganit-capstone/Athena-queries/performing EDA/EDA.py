import pandas as pd

# Load data
df = pd.read_csv('currency_data.csv')

# Summary statistics
print(df.describe())

# Check missing values
print(df.isnull().sum())

# Group by month and average EUR rate
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.to_period('M')
monthly_avg = df.groupby('month')['EUR'].mean()
print(monthly_avg)

# Plotting (optional)
import matplotlib.pyplot as plt
monthly_avg.plot(kind='line', title='Monthly Average EUR Rate')
plt.show()