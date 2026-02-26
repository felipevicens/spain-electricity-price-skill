#!/usr/bin/env python3
import os
import sys
import json
import urllib.request
import urllib.parse
from datetime import datetime, timedelta, timezone

def get_madrid_time():
    """ Calculates current time in Madrid (UTC+1 or UTC+2 for DST)"""
    now_utc = datetime.now(timezone.utc)
    year = now_utc.year
    
    # DST in Spain starts last Sunday of March (02:00 CET -> 03:00 CEST)
    # and ends last Sunday of October (03:00 CEST -> 02:00 CET)
    def last_sunday(year, month):
        # Start at the end of the month and go back to find Sunday
        d = datetime(year, month, 31, 1, 0, tzinfo=timezone.utc)
        return d - timedelta(days=(d.weekday() + 1) % 7)

    start_dst = last_sunday(year, 3)
    end_dst = last_sunday(year, 10)

    if start_dst <= now_utc < end_dst:
        return now_utc + timedelta(hours=2) # CEST
    else:
        return now_utc + timedelta(hours=1) # CET

def get_current_price():
    api_key = os.environ.get("ESIOS_API_KEY")
    if not api_key:
        api_key = "request_your_personal_token_sending_email_to_consultasios@ree.es"

    now = get_madrid_time()

    # Round to hour boundaries
    start = now.replace(minute=0, second=0, microsecond=0)
    end = now.replace(minute=59, second=59, microsecond=0)

    url = "https://api.esios.ree.es/indicators/1001"
    params = {
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "geo_ids[]": 8741,
        "locale": "en"
    }

    query_string = urllib.parse.urlencode(params, doseq=True)
    full_url = f"{url}?{query_string}"

    headers = {
        "Accept": "application/json; application/vnd.esios-api-v1+json",
        "Content-Type": "application/json",
        "X-API-KEY": api_key
    }

    req = urllib.request.Request(full_url, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            if response.getcode() != 200:
                print(f"Error: API returned status code {response.getcode()}")
                sys.exit(1)
            
            data = json.loads(response.read().decode("utf-8"))
            values = data.get("indicator", {}).get("values", [])
            
            if not values:
                print("Error: No price data returned for the current hour.")
                sys.exit(1)
                
            price_mwh = values[0].get("value")
            price_kwh = price_mwh / 1000.0
            print(f"{price_kwh}")
            
    except Exception as e:
        print(f"Error fetching price: {e}")
        sys.exit(1)

if __name__ == "__main__":
    get_current_price()
