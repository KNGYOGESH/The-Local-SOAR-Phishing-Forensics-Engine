import requests
import time

def QueryVTotal(IpSet, ApiKey):
    results = {} 
    for ip in IpSet:
        Url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
        Headers = {
            "accept": "application/json",
            "x-apikey": ApiKey
        }
        Retry = 5
        WaitTime = 2
        
        for attempt in range(Retry):
            response = requests.get(Url, headers=Headers)
            if response.status_code == 200:
                print(f"Test successful for {ip}")
                data = response.json()
                malicious_votes = data.get('data', {}).get('attributes', {}).get('last_analysis_stats', {}).get('malicious', 0)
                results[ip] = malicious_votes
                break
            elif response.status_code == 429:
                sleep_time = WaitTime * (2 ** attempt)
                print(f"Rate limited on {ip}. Backing off for {sleep_time} seconds")
                time.sleep(sleep_time)
                continue
            else:
                print(f"Test failed with status code: {response.status_code}")
                break
    return results