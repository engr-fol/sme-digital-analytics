import pandas as pd

def load_data(path='../data/sme_web_analytics_data.csv'):
    return pd.read_csv(path)

def compute_summary(df):
    return {
        'total_sessions': df['sessions'].sum(),
        'avg_bounce_rate': df['bounce_rate'].mean().round(2),
        'total_conversions': df['conversions'].sum(),
        'total_revenue': df['revenue_ngn'].sum().round(2)
    }
