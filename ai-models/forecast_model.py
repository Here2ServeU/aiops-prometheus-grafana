import requests
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Configuration
PROMETHEUS_URL = "http://prometheus:9090"  # Uses container name for network resolution
QUERY = 'histogram_quantile(0.9, sum by (le) (rate(http_request_duration_seconds_bucket[5m])))'

def fetch_and_forecast():
    # 1. Define time range (Last 6 hours)
    end_time = datetime.now().timestamp()
    start_time = (datetime.now() - timedelta(hours=6)).timestamp()
    
    print(f"[{datetime.now()}] Fetching data from Prometheus...")
    
    try:
        response = requests.get(
            f"{PROMETHEUS_URL}/api/v1/query_range",
            params={'query': QUERY, 'start': start_time, 'end': end_time, 'step': '1m'}
        )
        data = response.json()['data']['result']
        
        if not data:
            print("No metrics found. Ensure the app is receiving traffic.")
            return

        # 2. Convert to DataFrame
        values = data[0]['values']
        df = pd.DataFrame(values, columns=['timestamp', 'p90_latency'])
        df['p90_latency'] = df['p90_latency'].astype(float)
        
        # 3. Simple AIOps Logic: Moving Average & Trend
        df['moving_avg'] = df['p90_latency'].rolling(window=5).mean()
        latest_avg = df['moving_avg'].iloc[-1]
        
        print(f"Current P90 Latency Trend: {latest_avg:.4f}s")
        
        # 4. Forecast Threshold (Example: Alert if trend > 0.5s)
        if latest_avg > 0.5:
            print(">>> AIOps ALERT: Predicted latency breach detected!")
            
    except Exception as e:
        print(f"Error connecting to Prometheus: {e}")

if __name__ == "__main__":
    fetch_and_forecast()
