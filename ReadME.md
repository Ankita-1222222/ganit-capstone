# Ganit Capstone Project

## Project Overview & Objectives
This project fetches currency exchange data for the last 1 year using the Frankfurter API, uploads it to AWS S3, processes it with AWS Glue and Athena, automates data fetching with Lambda, and visualizes insights in Tableau.

## Steps to Run Python Scripts
- Navigate to `src/` folder.
- Run `python currency_data.py` to fetch and save currency data as CSV.

## How to Upload Data to S3
- Use AWS Console to upload CSV files from `data/` folder to your S3 bucket `currency-data.csv`.

## Glue & Athena Setup Instructions
- Create Glue Crawler to crawl S3 bucket data.
- Use Athena to query the Glue tables.

## How to Run and Schedule Lambda
- Deploy `lambda_function.py` as AWS Lambda function.
- Schedule it with CloudWatch Events to run periodically.
- Configure SNS topic for notifications.

## How to Connect Tableau to Athena
- Use Athena JDBC/ODBC driver in Tableau.
- Connect to Athena database and build dashboards.

## Screenshots and Notes About Data Insights
- Add Tableau screenshots in `Tableau-Dashboard/` folder.

## Challenges Faced
- Handling API rate limits.
- Fixing Tableau formula errors.
