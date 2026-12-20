
# Q3.3 - Server Log Analyzer
# Name: Harsha Sharma
# Enrollment No.: RU-25-11686

from datetime import datetime
from collections import Counter
import re


# ---------------- STEP 1: GENERATE SERVER LOG FILE ----------------

log_entries = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:05:12 INFO User login successful",
    "2026-12-20 09:10:25 WARNING High memory usage detected",
    "2026-12-20 09:15:30 INFO Database connection established",
    "2026-12-20 09:20:45 ERROR Database connection failed",
    "2026-12-20 09:25:10 INFO Server restarted successfully",
    "2026-12-20 09:30:15 WARNING Disk space running low",
    "2026-12-20 09:35:20 INFO User logout successful",
    "2026-12-20 09:40:30 ERROR File not found",
    "2026-12-20 09:45:40 INFO Backup process started",
    "2026-12-20 09:50:50 INFO Backup completed successfully",
    "2026-12-20 09:55:15 WARNING CPU usage is high",
    "2026-12-20 10:00:20 ERROR Network connection lost",
    "2026-12-20 10:05:25 INFO Network connection restored",
    "2026-12-20 10:10:30 INFO User login successful",
    "2026-12-20 10:15:35 WARNING Multiple login attempts detected",
    "2026-12-20 10:20:40 ERROR Authentication failed",
    "2026-12-20 10:25:45 INFO Server health check passed",
    "2026-12-20 10:30:50 INFO Database backup completed",
    "2026-12-20 10:35:55 ERROR Permission denied",
    "2026-12-20 10:40:10 INFO Server running normally",
    "2026-12-20 10:45:15 WARNING Response time is slow",
    "2026-12-20 10:50:20 INFO User login successful",
    "2026-12-20 10:55:25 ERROR Request processing failed",
    "2026-12-20 11:00:30 INFO Server shutdown completed"
]

# Write mode creates the file or overwrites an existing file
with open("server.log", "w") as file:
    for entry in log_entries:
        file.write(entry + "\n")

print("server.log created successfully!")


# ---------------- STEP 2: READ AND ANALYZE LOG FILE ----------------

total_lines = 0
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_frequency = Counter()

# Read mode is used to access the log file
with open("server.log", "r") as file:

    for line in file:

        total_lines += 1

        # Count characters, including spaces and newline
        total_characters += len(line)

        # Split line into words
        words = line.split()
        total_words += len(words)

        # Count severity levels
        for severity in severity_count:
            if severity in words:
                severity_count[severity] += 1
                break

        # Extract only the message after the severity level
        parts = line.split(maxsplit=3)

        if len(parts) == 4:
            message = parts[3]

            # Extract words and ignore punctuation/case
            clean_words = re.findall(r"[a-zA-Z]+", message.lower())

            word_frequency.update(clean_words)


# Get top 5 most frequent words
top_words = word_frequency.most_common(5)


# ---------------- STEP 3: CREATE FORMATTED REPORT ----------------

execution_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

report = f"""
==================================================
             SERVER LOG ANALYSIS REPORT
==================================================

Report Generated: {execution_time}

1. GENERAL STATISTICS
--------------------------------
Total Lines       : {total_lines}
Total Words       : {total_words}
Total Characters  : {total_characters}

2. SEVERITY LEVEL COUNT
--------------------------------
INFO              : {severity_count['INFO']}
WARNING           : {severity_count['WARNING']}
ERROR             : {severity_count['ERROR']}

3. TOP 5 MOST FREQUENT WORDS
--------------------------------
"""

for word, count in top_words:
    report += f"{word:<20} : {count}\n"

report += """
==================================================
                 END OF REPORT
==================================================
"""

# Write mode creates or overwrites report.txt
with open("report.txt", "w") as file:
    file.write(report)

print("report.txt generated successfully!")


# ---------------- STEP 4: APPEND EXECUTION LOG ----------------

# Append mode adds new content without deleting old content
with open("audit.txt", "a") as file:
    file.write(
        f"Program executed at: {execution_time}\n"
    )

print("Execution timestamp appended to audit.txt!")


# ---------------- STEP 5: DISPLAY REPORT ----------------

print(report)

print("All operations completed successfully!")
