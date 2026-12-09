# SENTINELSOC

# MINI SOC THREAT DETECTION SYSTEM

# Language: Python

print("================================")

print("       SENTINELSOC")

print("   SECURITY MONITORING SYSTEM")

print("================================")

# SAMPLE SECURITY LOGS

logs = [

    "192.168.1.10 FAILED",

    "192.168.1.10 FAILED",

    "192.168.1.10 FAILED",

    "192.168.1.10 SUCCESS",

    "192.168.1.25 FAILED",

    "192.168.1.25 FAILED",

    "192.168.1.30 SUCCESS",

    "192.168.1.40 FAILED",

    "192.168.1.40 FAILED",

    "192.168.1.40 FAILED",

    "192.168.1.40 FAILED"

]

# COUNT LOGIN ACTIVITIES

failed_attempts = {}

successful_logins = {}

failed = 0

successful = 0

for log in logs:

    ip, status = log.split()

    if status == "FAILED":

        failed += 1

        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

    elif status == "SUCCESS":

        successful += 1

        successful_logins[ip] = successful_logins.get(ip, 0) + 1

# SECURITY DASHBOARD

print("\nSECURITY DASHBOARD")

print("------------------------")

print("TOTAL EVENTS:", len(logs))

print("FAILED LOGINS:", failed)

print("SUCCESSFUL LOGINS:", successful)

# THREAT CLASSIFICATION

high = 0

medium = 0

low = 0

for ip, attempts in failed_attempts.items():

    if attempts >= 4:

        high += 1

    elif attempts >= 2:

        medium += 1

    else:

        low += 1

print("\nTHREAT OVERVIEW")

print("------------------------")

print("HIGH ALERTS:", high)

print("MEDIUM ALERTS:", medium)

print("LOW ALERTS:", low)

# SECURITY INCIDENT REPORT

print("\n================================")

print("     SECURITY INCIDENT REPORT")

print("================================")

for ip, attempts in failed_attempts.items():

    if attempts >= 4:

        severity = "HIGH"

        action = "Investigate immediately"

    elif attempts >= 2:

        severity = "MEDIUM"

        action = "Monitor and investigate"

    else:

        severity = "LOW"

        action = "Continue monitoring"

    print("\nIP ADDRESS:", ip)

    print("FAILED ATTEMPTS:", attempts)

    print("SUCCESSFUL LOGIN:",

          "YES" if ip in successful_logins else "NO")

    print("SEVERITY:", severity)

    print("RECOMMENDED ACTION:", action)

print("\n================================")

print("   INCIDENT REPORT COMPLETED")

print("================================")
