import requests

def PingVTotal(ApiKey):
    Url = "https://www.virustotal.com/api/v3/domains/example.com"
    Headers = {
        "accept": "application/json",
        "x-apikey": ApiKey
    }
    try:
        response = requests.get(Url, headers=Headers)
        if response.status_code == 200:
            print("Test successful")
            return True
        elif response.status_code == 401:
            print("Test failed: unauthorized, check API key")
            return False
        else:
            print(f"Test failed with status code: {response.status_code}")
            return False
    except requests.RequestException as e:
        print(f"Test failed due to network error: {e}")
        return False