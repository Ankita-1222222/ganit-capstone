import json
import boto3
import requests
from datetime import datetime, timedelta
import pandas as pd
from io import StringIO

s3 = boto3.client('s3')
bucket_name = 'ganit-currency-data'

sns = boto3.client('sns')
topic_arn = 'arn:aws:sns:region:account-id:CurrencyDataNotification'
# After successful upload
sns.publish(
    TopicArn=topic_arn,
    Message='Currency data updated successfully in S3!',
    Subject='Currency Data Update'
)

def lambda_handler(event, context):
    # Define date range (last 1 year)
    end_date = datetime.today()
    start_date = end_date - timedelta(days=365)
    start_str = start_date.strftime('%Y-%m-%d')
    end_str = end_date.strftime('%Y-%m-%d')

    url = f"https://api.frankfurter.app/{start_str}..{end_str}?from=USD&to=EUR,GBP,INR"
    response = requests.get(url)
    data = response.json()

    rates = data['rates']
    df = pd.DataFrame.from_dict(rates, orient='index')
    df.index.name = 'date'
    df.reset_index(inplace=True)

    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)

    s3.put_object(Bucket=bucket_name, Key='currency_data.csv', Body=csv_buffer.getvalue())

    return {
        'statusCode': 200,
        'body': json.dumps('Data uploaded to S3 successfully!')
    }