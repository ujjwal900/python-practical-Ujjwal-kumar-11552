# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 4
# Question No: 4.2

# CSV to JSON, XML and HTML structured data ETL pipeline
import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

csv_file = "student_records.csv"
records = [
    {"ID": 1, "Name": "Aarav", "Branch": "AIML", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Diya", "Branch": "CSE", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Kabir", "Branch": "AIML", "Score": 92, "Status": "Pass"},
    {"ID": 4, "Name": "Meera", "Branch": "ECE", "Score": 54, "Status": "Pass"},
    {"ID": 5, "Name": "Ishaan", "Branch": "CSE", "Score": 39, "Status": "Fail"},
    {"ID": 6, "Name": "Anaya", "Branch": "AIML", "Score": 81, "Status": "Pass"},
    {"ID": 7, "Name": "Rohan", "Branch": "ECE", "Score": 67, "Status": "Pass"},
    {"ID": 8, "Name": "Sara", "Branch": "CSE", "Score": 95, "Status": "Pass"},
    {"ID": 9, "Name": "Vivaan", "Branch": "AIML", "Score": 43, "Status": "Pass"},
    {"ID": 10, "Name": "Tara", "Branch": "ECE", "Score": 72, "Status": "Pass"}
]

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open(csv_file, "r", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = float(input("Enter minimum score threshold (0-100): "))
cleaned = [row for row in data if row["Score"] >= threshold]

groups = {}
for row in data:
    groups.setdefault(row["Branch"], []).append(row["Score"])

print("\nSummary by branch:")
for branch, scores in groups.items():
    print(branch, "| count:", len(scores), "| mean:", round(mean(scores), 2),
          "| min:", min(scores), "| max:", max(scores))

with open("cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    "<tr>" + "".join(f"<td>{row[key]}</td>" for key in row) + "</tr>"
    for row in cleaned
)
html = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse}
th,td{border:1px solid #999;padding:8px}th{background:#e8eef7}</style>
</head><body><h1>Filtered Student Report</h1><table><tr>
<th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>""" + html_rows + "</table></body></html>"

with open("student_report.html", "w", encoding="utf-8") as file:
    file.write(html)

print("\nExported cleaned_students.json, cleaned_students.xml and student_report.html")
print("Filtered records:", len(cleaned))
