import pandas as pd
import numpy as np

def load_and_clean_data(filepath):
    df = pd.read_csv(filepath, encoding='latin1')

    df['Order Date'] = pd.to_datetime(df['Order Date'])

   
    df = df[df['Sales'] > 0]

    return df


def calculate_rfm(df):
    snapshot_date = df['Order Date'].max() + pd.Timedelta(days=1)

    rfm = df.groupby('Customer ID').agg({
        'Order Date': lambda x: (snapshot_date - x.max()).days,
        'Order ID': 'count',
        'Sales': 'sum'
    })

    rfm.rename(columns={
        'Order Date': 'Recency',
        'Order ID': 'Frequency',
        'Sales': 'Monetary'
    }, inplace=True)

    return rfm


def assign_rfm_scores(rfm):
    rfm['R_score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])
    rfm['F_score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
    rfm['M_score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])

    rfm['RFM_Score'] = (
        rfm['R_score'].astype(str) +
        rfm['F_score'].astype(str) +
        rfm['M_score'].astype(str)
    )

    return rfm


def segment_customers(rfm):
    def segment(row):
        if row['RFM_Score'] == '555':
            return 'Champions'
        elif int(row['F_score']) >= 4:
            return 'Loyal Customers'
        elif int(row['R_score']) <= 2:
            return 'At Risk'
        else:
            return 'Regular Customers'

    rfm['Segment'] = rfm.apply(segment, axis=1)
    return rfm