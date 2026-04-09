import os

import LogIpQueryScript
import APICall
import QueryAPI

IpSet = LogIpQueryScript.AllIps()
ApiKey = os.environ.get("VTAPIKey") 

if ApiKey is None:
    print("Error: VTAPIKey environment variable not set.")
    exit(1)

is_connected = APICall.PingVTotal(ApiKey)

if is_connected:
    print("Engine Status: GREEN")
    results = QueryAPI.QueryVTotal(IpSet, ApiKey) 
    print(results)
else:
    print("Engine Status: RED")