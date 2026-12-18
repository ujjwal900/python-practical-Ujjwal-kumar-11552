# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 4
# Question No: 4.1

# Generate and analyze a sample server log file
from datetime import datetime, timedelta
from collections import Counter

log_file = "server.log"
report_file = "report.txt"
audit_file = "audit.txt"

levels = ["INFO", "WARNING", "ERROR"]
messages = [
    "User login successful",
    "Database connection established",
    "Disk space running low",
    "Request processing failed",
    "Backup completed successfully",
    "Network response delayed"
]

# Create a sample log with 24 entries
start = datetime.now() - timedelta(hours=24)
with open(log_file, "w", encoding="utf-8") as file:
    for i in range(24):
        timestamp = start + timedelta(hours=i)
        level = levels[i % len(levels)]
        message = messages[i % len(messages)]
        file.write(f"{timestamp:%Y-%m-%d %H:%M:%S} {level} {message}\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

word_counter = Counter()
severity_count = {"INFO": 0, "WARNING": 0, "ERROR": 0}
for line in lines:
    parts = line.split()
    if len(parts) >= 3:
        severity = parts[2]
        if severity in severity_count:
            severity_count[severity] += 1
        word_counter.update(word.lower().strip(".,:;!?") for word in parts[3:])

total_words = sum(len(line.split()) for line in lines)
total_characters = sum(len(line) for line in lines)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_characters}",
    f"INFO: {severity_count['INFO']}",
    f"WARNING: {severity_count['WARNING']}",
    f"ERROR: {severity_count['ERROR']}",
    "Top 5 frequent message words:"
]
report.extend(f"{word}: {count}" for word, count in word_counter.most_common(5))

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open(audit_file, "a", encoding="utf-8") as file:
    file.write("Executed at: " + datetime.now().isoformat(timespec="seconds") + "\n")

print("\n".join(report))
print(f"\nCreated {log_file}, {report_file}, and updated {audit_file}.")
