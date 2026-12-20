
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------
# 1. Create student marks DataFrame
# --------------------------------

subjects = [
    "Mathematics", "Physics", "Chemistry",
    "Computer Science", "English"
]

marks = [
    [92, 88, 85, 96, 90],
    [78, 82, 80, 86, 84],
    [65, 70, 68, 72, 75],
    [55, 60, 58, 62, 64],
    [95, 91, 93, 98, 89],
    [83, 79, 85, 88, 82],
    [72, 75, 70, 78, 80],
    [48, 52, 55, 58, 60],
    [88, 90, 86, 92, 94],
    [69, 66, 72, 70, 68],
    [91, 87, 90, 94, 92],
    [76, 73, 78, 80, 75],
    [59, 63, 61, 65, 62],
    [84, 86, 82, 89, 87],
    [97, 94, 96, 99, 95],
    [67, 71, 69, 73, 70],
    [80, 84, 81, 85, 83],
    [52, 57, 54, 60, 56],
    [89, 92, 88, 90, 91],
    [74, 77, 73, 79, 76],
    [93, 89, 91, 95, 94],
    [62, 65, 64, 68, 66],
    [86, 83, 87, 91, 88],
    [70, 68, 74, 76, 72],
    [99, 96, 97, 100, 98]
]

df = pd.DataFrame(marks, columns=subjects)

df.insert(
    0, "Student",
    [f"Student {i:02d}" for i in range(1, 26)]
)

# --------------------------------
# 2. Calculate total and percentage
# --------------------------------

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / len(subjects)

# --------------------------------
# 3. Assign grades
# --------------------------------

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# --------------------------------
# 4. Display calculations
# --------------------------------

print("STUDENT MARKS DATA")
print(df.to_string(index=False))

print("\nSUBJECT-WISE AVERAGE MARKS")
print(df[subjects].mean().round(2))

print("\nGRADE DISTRIBUTION")
print(df["Grade"].value_counts().sort_index())

# --------------------------------
# 5. Bar Chart: Average marks
# --------------------------------

averages = df[subjects].mean()

plt.figure(figsize=(10, 6))

bars = plt.bar(
    averages.index,
    averages.values,
    color=["skyblue", "orange", "lightgreen",
           "salmon", "violet"],
    edgecolor="black",
    label="Average Marks"
)

# Display values above bars
plt.bar_label(bars, fmt="%.1f", padding=4)

plt.title("Average Marks by Subject",
          fontsize=16, fontweight="bold")

plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0, 110)
plt.xticks(rotation=18)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.tight_layout()
plt.savefig("subject_average_bar_chart.png",
            dpi=300, bbox_inches="tight")
plt.show()

# --------------------------------
# 6. Pie Chart: Grade distribution
# --------------------------------

grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

# Explode the grade with the highest count
explode = [
    0.1 if count == grade_counts.max() else 0
    for count in grade_counts.values
]

plt.figure(figsize=(9, 7))

plt.pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    shadow=True
)

plt.title("Grade Distribution of Students",
          fontsize=16, fontweight="bold")

plt.legend(
    labels=[
        f"Grade {grade}: {count} students"
        for grade, count in grade_counts.items()
    ],
    title="Grades",
    loc="center left",
    bbox_to_anchor=(1, 0.5)
)

plt.tight_layout()
plt.savefig("grade_distribution_pie_chart.png",
            dpi=300, bbox_inches="tight")
plt.show()

# --------------------------------
# 7. Histogram: Overall percentages
# --------------------------------

plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="mediumpurple",
    edgecolor="black",
    alpha=0.85,
    label="Number of Students"
)

plt.title("Distribution of Overall Percentages",
          fontsize=16, fontweight="bold")

plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.tight_layout()
plt.savefig("overall_percentage_histogram.png",
            dpi=300, bbox_inches="tight")
plt.show()

print("\nAll three charts saved successfully!")
