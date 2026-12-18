# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 5
# Question No: 5.2

# Student performance analysis with Pandas and Matplotlib
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i:02d}" for i in range(1, 21)],
    "Python": [78, 85, 67, 92, 56, 73, 88, 61, 95, 69, 81, 74, 59, 90, 83, 77, 64, 86, 71, 93],
    "AIML":   [82, 79, 70, 94, 60, 75, 91, 65, 89, 72, 84, 78, 62, 88, 86, 80, 68, 90, 74, 96],
    "DSA":    [75, 88, 64, 90, 58, 79, 85, 63, 92, 71, 80, 76, 55, 87, 89, 73, 66, 84, 77, 91],
    "Stats":  [80, 83, 69, 91, 62, 72, 87, 60, 94, 68, 82, 75, 57, 89, 85, 78, 65, 88, 70, 95],
    "English":[84, 81, 72, 89, 65, 77, 90, 68, 93, 74, 86, 79, 63, 92, 88, 82, 70, 91, 76, 94]
}
df = pd.DataFrame(data)
subjects = ["Python", "AIML", "DSA", "Stats", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"
df["Grade"] = df["Percentage"].apply(grade)

averages = df[subjects].mean()
print("Subject averages:\n", averages)
print("\nStudent results:\n", df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

# 1. Grouped-style subject average bar chart (one bar per subject)
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(averages.index, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f")
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# 2. Grade distribution pie chart
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.12 if grade_name == grade_counts.idxmax() else 0 for grade_name in grade_counts.index]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(grade_counts.index, title="Grades")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# 3. Overall percentage histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved three PNG charts and student_performance.csv")
