import requests
import pandas as pd
from datetime import datetime, timedelta

# 1. Configuration
PROMETHEUS_URL = "http://localhost:9090"
# Querying the 90th percentile latency for our Express app
QUERY = 'histogram_quantile(0.9, sum by (le) (rate(http_request_duration_seconds_bucket[5m])))'

# 2. Define Time Range (Last 24 hours)
end_time = datetime.now().timestamp()
start_time = (datetime.now() - timedelta(hours=24)).timestamp()
step = '1m'  # Data point every 1 minute

# 3. Fetch Data from Prometheus API
response = requests.get(
    f"{PROMETHEUS_URL}/api/v1/query_range",
    params={
        'query': QUERY,
        'start': start_time,
        'end': end_time,
        'step': step
    }
)

# 4. Process and Transform into Dataframe
data = response.json()['data']['result']
if data:
    # Extract timestamps and values
    values = data[0]['values']
    df = pd.DataFrame(values, columns=['timestamp', 'p90_latency'])
    
    # Convert types for ML readiness
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s')
    df['p90_latency'] = df['p90_latency'].astype(float)
    
    # Set index for time-series operations
    df.set_index('timestamp', inplace=True)
    
    print("Ingestion Complete. Dataframe Preview:")
    print(df.head())
else:
    print("No data found. Ensure your app is running and generating traffic.")
