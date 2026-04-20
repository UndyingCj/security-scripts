# 🔐 Security Scripts

A collection of beginner blue team security tools built in Python, developed as part of my journey toward becoming a SOC analyst.

These scripts were created to reinforce practical concepts studied through the **TryHackMe SOC Level 1** learning path, including log analysis, threat detection, and phishing investigation.

---

## 📁 Scripts

### 1. `log_analyser.py` — Log File Analyser
Reads a system log file and flags suspicious activity such as failed login attempts and invalid password entries. Also identifies the most frequently appearing IP addresses, helping to spot potential brute-force attacks.

**Key concepts:** Log analysis, pattern matching, brute-force detection, IOC identification

```bash
python log_analyser.py
```

---

### 2. `password_checker.py` — Password Strength Checker
Evaluates the strength of a password against security best practices — checking length, character variety, and whether the password appears on a common passwords list. Returns a score out of 5 with actionable feedback.

**Key concepts:** Password policy, security hygiene, user awareness

```bash
python password_checker.py
```

---

### 3. `phishing_analyser.py` — Phishing Email Header Analyser
Parses raw email headers to extract sender information, routing IPs, and subject lines. Flags red flags such as Reply-To mismatches (a common spoofing indicator) and urgency language commonly used in phishing attacks.

**Key concepts:** Phishing analysis, email spoofing, header investigation, social engineering indicators

```bash
python phishing_analyser.py
```

---

## 🛠️ Requirements

- Python 3.x
- No external libraries required — uses built-in `re` and `collections` modules only

---

## 📚 Background

I am actively working toward a career in cyber security, currently:

- 📖 **TryHackMe SOC Level 1** — 41% complete
- 🎯 **Blue Team Level 1 (BTL1)** — In preparation
- 🎯 **CompTIA Security+** — Planned for 2026

These scripts are part of my hands-on learning approach — building real tools that reflect what SOC analysts do day to day.

---

## 👤 Author

**Chijioke Kalu**  
Aspiring Cyber Security Professional | Vilnius, Lithuania  
[LinkedIn](https://www.linkedin.com/in/chijioke-kalu-69a260214/) | chiji470@gmail.com
