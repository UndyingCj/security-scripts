# phishing_analyser.py
# Analyses email headers for signs of phishing/spoofing

import re

def analyse_header(header_text):
    print("=== EMAIL HEADER ANALYSIS ===\n")
    warnings = []

    # Extract From address
    from_match = re.search(r'From:.*?([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)', header_text)
    if from_match:
        print(f"[*] From: {from_match.group(1)}")

    # Extract Reply-To
    reply_match = re.search(r'Reply-To:.*?([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)', header_text)
    if reply_match:
        reply = reply_match.group(1)
        print(f"[*] Reply-To: {reply}")
        if from_match and reply != from_match.group(1):
            warnings.append("Reply-To differs from From address — possible spoofing")

    # Extract IPs from Received headers
    ips = re.findall(r'Received:.*?(\b(?:\d{1,3}\.){3}\d{1,3}\b)', header_text)
    if ips:
        print(f"[*] IPs found in routing: {', '.join(set(ips))}")

    # Check for urgency words in subject
    subject_match = re.search(r'Subject:(.*)', header_text)
    if subject_match:
        subject = subject_match.group(1)
        print(f"[*] Subject: {subject.strip()}")
        urgency_words = ["urgent", "verify", "suspend", "click", "immediately", "alert"]
        found = [w for w in urgency_words if w in subject.lower()]
        if found:
            warnings.append(f"Urgency words in subject: {', '.join(found)}")

    # Print warnings
    print("\n=== WARNINGS ===")
    if warnings:
        for w in warnings:
            print(f"[!] {w}")
    else:
        print("No obvious red flags detected.")

# Test with a sample header
sample_header = """
From: support@paypa1.com
Reply-To: hacker@malicious.ru
Subject: URGENT: Verify your account immediately or it will be suspended
Received: from 192.168.99.1 (unknown)
"""

analyse_header(sample_header)
