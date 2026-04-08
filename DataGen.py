# Generated through AI
import random
from datetime import datetime, timedelta

# Documentation IP blocks to ensure safety
IP_BLOCKS = ["203.0.113.", "198.51.100.", "192.0.2."]

USERS = ["employee.name", "admin.update", "j.doe", "s.smith", "administrator", "service.account"]
DOMAINS = ["yourcompany.local", "bad-actor-domain.net", "paypal-security-update-now.com"]

def get_random_ip():
    return random.choice(IP_BLOCKS) + str(random.randint(1, 254))

def get_random_time(base_time):
    random_seconds = random.randint(1, 3600)
    return base_time + timedelta(seconds=random_seconds)

def generate_phishing(timestamp, alert_num):
    ip = get_random_ip()
    user = random.choice(USERS)
    time_str = timestamp.strftime("%a, %d %b %Y %H:%M:%S +0000")
    
    return f"""-----------------------------------------------------------------------------
[ALERT {alert_num}] MOCK PHISHING EMAIL HEADERS
-----------------------------------------------------------------------------
Return-Path: <bounces+alert=security-update@mailout.{DOMAINS[1]}>
Received: from mailout.{DOMAINS[1]} ({ip}) 
  by inbound-mail.{DOMAINS[0]} with ESMTP id {random.randint(1000000, 9999999)};
  {time_str}
DKIM-Signature: v=1; a=rsa-sha256; c=relaxed/relaxed; 
  d={DOMAINS[1]}; s=default;
  h=From:To:Subject:Date:Message-ID;
Received-SPF: SoftFail (domain of mailout.{DOMAINS[1]} does not designate {ip} as permitted sender)
From: "IT Support Desk" <admin-update@{DOMAINS[2]}>
Reply-To: <attacker-drop@protonmail.fake.com>
To: <{user}@{DOMAINS[0]}>
Subject: URGENT: Mandatory Office 365 Password Expiration in 2 Hours
Date: {time_str}
Message-ID: <{timestamp.strftime("%Y%m%d%H%M%S")}.A1B2C3D4E5@mailout.{DOMAINS[1]}>
X-Spam-Status: Yes, score={round(random.uniform(5.0, 8.5), 1)}
X-Spam-Report: 
    * 2.5 SUSPICIOUS_DOMAIN_SENDER
    * 1.8 SPF_SOFTFAIL
    * 2.5 URGENT_SUBJECT_LURES
"""

def generate_4625(timestamp, alert_num):
    ip = get_random_ip()
    user = random.choice(USERS)
    time_str = timestamp.strftime("%m/%d/%Y %I:%M:%S %p")
    
    return f"""-----------------------------------------------------------------------------
[ALERT {alert_num}] SIMULATED WINDOWS EVENT LOG - EVENT ID 4625 (FAILED LOGON)
-----------------------------------------------------------------------------
Log Name:      Security
Source:        Microsoft-Windows-Security-Auditing
Date:          {time_str}
Event ID:      4625
Task Category: Logon
Level:         Information
Keywords:      Audit Failure
User:          N/A
Computer:      SRV-FILE-01.{DOMAINS[0]}
Description:
An account failed to log on.

Account For Which Logon Failed:
    Security ID:        NULL SID
    Account Name:       {user}
    Account Domain:     YOURCOMPANY

Failure Information:
    Failure Reason:     Unknown user name or bad password.
    Status:             0xC000006D
    Sub Status:         0xC000006A

Network Information:
    Workstation Name:   -
    Source Network Address: {ip}
    Source Port:        {random.randint(40000, 65000)}
"""

def generate_4624(timestamp, alert_num):
    ip = get_random_ip()
    user = random.choice(USERS)
    time_str = timestamp.strftime("%m/%d/%Y %I:%M:%S %p")
    
    return f"""-----------------------------------------------------------------------------
[ALERT {alert_num}] SIMULATED WINDOWS EVENT LOG - EVENT ID 4624 (SUCCESSFUL LOGON)
-----------------------------------------------------------------------------
Log Name:      Security
Source:        Microsoft-Windows-Security-Auditing
Date:          {time_str}
Event ID:      4624
Task Category: Logon
Level:         Information
Keywords:      Audit Success
User:          N/A
Computer:      SRV-FILE-01.{DOMAINS[0]}
Description:
An account was successfully logged on.

New Logon:
    Security ID:        YOURCOMPANY\\{user}
    Account Name:       {user}
    Account Domain:     YOURCOMPANY
    Logon ID:           0x{random.randint(100000, 999999)}

Network Information:
    Workstation Name:   -
    Source Network Address: {ip}
    Source Port:        {random.randint(40000, 65000)}
"""

def generate_file(filename, num_events):
    base_time = datetime(2026, 4, 8, 8, 0, 0)
    events_generated = 0
    
    with open(filename, 'w') as f:
        f.write("=============================================================================\n")
        f.write("SIMULATED INCIDENT ALERT DATA\n")
        f.write(f"DATE: {base_time.strftime('%Y-%m-%d')}\n")
        f.write("=============================================================================\n\n")
        
        for i in range(1, num_events + 1):
            base_time = get_random_time(base_time)
            event_type = random.choice(["phishing", "4624", "4625"])
            
            if event_type == "phishing":
                f.write(generate_phishing(base_time, i) + "\n")
            elif event_type == "4624":
                f.write(generate_4624(base_time, i) + "\n")
            else:
                f.write(generate_4625(base_time, i) + "\n")
                
        f.write("=============================================================================\n")
        f.write("END OF SIMULATED DATA\n")
        f.write("=============================================================================\n")
        
    print(f"Successfully generated {num_events} events and saved to {filename}")

if __name__ == "__main__":
    generate_file("simulated_alerts_600.txt", 600)