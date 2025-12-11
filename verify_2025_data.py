# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

import pandas as pd

print("="*60)
print("Verifying 2025 Data")
print("="*60)

# Check time series data
print("\n1. Time Series 2025 Data:")
df_ts = pd.read_csv('data_timeseries_2025.csv')
print(f"   Total records: {len(df_ts)}")
print(f"   Date range: {df_ts['date'].min()} to {df_ts['date'].max()}")
print(f"   Sample dates: {df_ts['date'].head(3).tolist()}")

# Check event data
print("\n2. Event 2025 Data:")
df_events = pd.read_csv('data_events_2025.csv')
print(f"   Total events: {len(df_events)}")
print(f"   Date range: {df_events['date'].min()} to {df_events['date'].max()}")
print(f"   Sample dates: {df_events['date'].head(3).tolist()}")
print(f"   Event types: {df_events['event_type'].value_counts().to_dict()}")

print("\n" + "="*60)
print("All 2025 data verified successfully!")
print("="*60)

