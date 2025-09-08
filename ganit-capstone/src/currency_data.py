import requests
import pandas as pd
from datetime import datetime, timedelta

# Define date range (last 1 year)
end_date = datetime.today()
start_date = end_date - timedelta(days=365)

# Format dates as yyyy-mm-dd
start_str = start_date.strftime('%Y-%m-%d')
end_str = end_date.strftime('%Y-%m-%d')

# API URL
url = f"https://api.frankfurter.app/{start_str}..{end_str}?from=USD&to=EUR,GBP,INR"

# Fetch data
response = requests.get(url)
data = response.json()

# Convert to DataFrame
rates = data['rates']
df = pd.DataFrame.from_dict(rates, orient='index')
df.index.name = 'date'
df.reset_index(inplace=True)

# Save to CSV
df.to_csv('currency_data.csv', index=False)

print("Data fetched and saved to currency_data.csv")