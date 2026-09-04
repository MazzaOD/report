from datetime import datetime
import pandas as pd


def enrich_data(df):
    now = datetime.utcnow()

    # Ensure dates exist before converting
    if 'CreatedDate' in df.columns:
        df['CreatedDate'] = df['CreatedDate'].astype(str)
        df['CreatedDate'] = df['CreatedDate'].apply(lambda x: x.split()[0])
        df['CreatedDate'] = pd.to_datetime(df['CreatedDate'], errors='coerce')
        df['Age_Days'] = (now - df['CreatedDate']).dt.days
    else:
        df['Age_Days'] = 0

    if 'LastModifiedDate' in df.columns:
        df['LastModifiedDate'] = df['LastModifiedDate'].astype(str)
        df['LastModifiedDate'] = df['LastModifiedDate'].fillna('').astype(str).apply(lambda x: x.split()[0] if x.strip() else '')
        df['LastModifiedDate'] = pd.to_datetime(df['LastModifiedDate'], errors='coerce')
        df['Days_Since_Update'] = (now - df['LastModifiedDate']).dt.days
    else:
        df['Days_Since_Update'] = 0

    return df


def generate_summary(df):
    def safe_count(col):
        return df[col].value_counts().to_dict() if col in df else {}

    high_priority = df[df['Priority'].isin(['P1', 'P2'])] if 'Priority' in df else df
    stale_cases = df[df['Days_Since_Update'] > 3]
    aging_cases = df[df['Age_Days'] > 7]

    summary = {
        "Total Cases": len(df),
        "High Priority (P1/P2)": len(high_priority),
        "Stale Cases (>3 days)": len(stale_cases),
        "Aging Cases (>7 days)": len(aging_cases),
        "By Category": safe_count('Issue_Category__c'),
        "By Product": safe_count('Product__c'),
        "By Team": safe_count('Team_Assigned__c'),
        "High Priority by Category": (
            high_priority['Issue_Category__c'].value_counts().to_dict()
            if 'Issue_Category__c' in df else {}
        )
    }

    return summary


def save_report(df):
    filename = f"daily_report_{datetime.utcnow().strftime('%Y-%m-%d')}.csv"
    df.to_csv(filename, index=False)
    return filename
