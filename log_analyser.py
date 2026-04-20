# log_analyser.py
# Reads a log file and flags suspicious activity

import re
from collections import Counter

def analyse_logs(filepath):
    suspicious = []
    ip_counter = Counter()
    
    with open(filepath, 'r') as f:
        lines = f.readlines()

    for line in lines:
        # Flag failed login attempts
        if "failed" in line.lower() or "invalid" in line.lower():
            suspicious.append(line.strip())

        # Extract IPs and count them
        ip_match = re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', line)
        for ip in ip_match:
            ip_counter[ip] += 1

    print("=== SUSPICIOUS ACTIVITY ===")
    if suspicious:
        for s in suspicious:
            print(f"[!] {s}")
    else:
        print("None found.")

    print("\n=== TOP IPs ===")
    for ip, count in ip_counter.most_common(5):
        print(f"{ip} — {count} appearances")

# Test it with a sample log file
sample_logs = """
192.168.1.1 - Failed login attempt for user admin
10.0.0.5 - Successful login for user john
192.168.1.1 - Invalid password for user root
172.16.0.1 - Failed login attempt for user guest
192.168.1.1 - Failed login attempt for user admin
"""

with open("sample.log", "w") as f:
    f.write(sample_logs)

analyse_logs("sample.log")
