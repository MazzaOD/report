from simple_salesforce import Salesforce
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

def get_salesforce_connection():
    return Salesforce(
        username=os.getenv("SF_USERNAME"),
        password=os.getenv("SF_PASSWORD"),
        security_token=os.getenv("SF_TOKEN")
    )


# def fetch_cases(start_date, end_date):
#     sf = get_salesforce_connection()

#     query = f"""
#     SELECT
#         CaseNumber,
#         Subject,
#         Status,
#         Priority,
#         CreatedDate,
#         LastModifiedDate,
#         Product__c,
#         Component__c,
#         Team_Assigned__c,
#         Technical_Owner__c,
#         Issue_Category__c,
#         Issue_Subcategory__c
#     FROM Case
#     WHERE LastModifiedDate >= {start_date}
#     AND LastModifiedDate <= {end_date}
#     """

#     results = sf.query_all(query)
#     records = results['records']

#     df = pd.DataFrame(records)
#     df = df.drop(columns='attributes', errors='ignore')

#     df['CreatedDate'] = pd.to_datetime(df['CreatedDate'])
#     df['LastModifiedDate'] = pd.to_datetime(df['LastModifiedDate'])

#     return df

def fetch_cases(start_date=None, end_date=None):
    import pandas as pd
    return pd.read_csv("test_data.csv")