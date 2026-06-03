from turtle import st
import matplotlib.pyplot as plt
import pandas as pd

students = pd.read_csv("STUDENT_PERFORMANCE_ANALYSIS/Students.csv")
attendance = pd.read_csv("STUDENT_PERFORMANCE_ANALYSIS/Attendance.csv")

print("\n" + "=" * 70)
print("         STUDENT PERFORMANCE ANALYSIS REPORT")
print("=" * 70)
print()
print()

print("  [1] TOTAL STUDENTS ANALYZED  ".center(50,"*"))
print("-" * 40)
print(students.to_string())
print()
print()

print("  [2] FIRST 5 ROWS  ".center(50,"*"))
print("-" * 40)
print(students.head().to_string())
print()

print("  [3] LAST 5 ROWS  ".center(50,"*"))
print("-" * 40)
print(students.tail().to_string())
print()
print()

print("  [4] DATA INFO  ".center(50,"*"))
print("-" * 40)
print(students.info())
print()
print()

print("  [5] DESCRIPTIVE STATISTICS  ".center(50,"*"))
print("-" * 40)
print(students.describe().to_string())
print()
print()

print(" [6] NULL VALUE ".center(50,"*"))
print("-" * 40)
print(students.isnull().sum().to_string())
print()
print()

print ( " [7] FILL MISSING VALUES ".center(50,"*"))
print("-" * 40)
students["Age"] = students["Age"].fillna(students["Age"].mean())
print(students)
print()
print()

print(" [8] REMOVE DUBLICATE VALUES ".center(50,"*"))
print("-" * 40)
students.drop_duplicates(inplace=True)
print(students)
print()
print()

print(" [9] ILOC METHOD ".center(50,"*"))
print("-" * 40)
print(students.iloc[0:5])
print()
print()

print(" [10] LOC METHOD ".center(50,"*"))
print("-" * 40) 
print(students.loc[
    students["Marks"] > 85,
      ["Name", "Marks"]
    ]
)
print()
print()

print(" [11] MEAN MARKS ".center(50,"*"))
print("-" * 40)
print(students["Marks"].mean())
print()
print()

print(" [12] MEDIAN MARKS ".center(50,"*"))
print("-" * 40)
print(students["Marks"].median())
print()
print()

print(" [13] MODE MARKS ".center(50,"*"))
print("-" * 40)
print("MARKS :" + str(students["Marks"].mode().iloc[0]))
print()
print()

print(" [14] SORT VALUES ".center(50,"*"))
print("-" * 40)
sorted_students = students.sort_values(
    by="Marks",
    ascending=False
)

print("\nTOP STUDENTS")

print(
    sorted_students[
        ["Name", "Marks"]
    ]
)
print()
print()

print(" [15] GROUP BY ".center(50,"*"))
print("-" * 40)
print(students.groupby("Department")["Marks"].mean().to_string())
print()
print()


print(" [16] VALUE COUNTS ".center(50,"*"))
print("-" * 40)
print("\nSTUDENTS PER DEPARTMENT")
print(students["Department"].value_counts())
print()
print()

print(" [17] MERGE DATAFRAMES ".center(50,"*"))
print("-" * 40)
merg = pd.merge(students, attendance, on="StudentID")
print(merg)
print()
print()

new_students = pd.DataFrame({
    "StudentID":[107],
    "Name":["Rahul"],
    "Department":["MECH"],
    "Age":[22],
    "Marks":[80]
})

combined_df = pd.concat(
    [students, new_students],
    ignore_index=True
)

print("\nAFTER CONCAT")

print(combined_df)
combined_df.to_csv(
    "cleaned_students.csv",
    index=False
)

print("\n" + "=" * 70)
print("  GRAPHICAL ANALYSIS ".center(70,"*"))
print("=" * 70)
dept_marks = students.groupby("Department")["Marks"].mean()

dept_marks.plot(kind="bar")

plt.title("Average Marks by Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")

plt.show()

print("\nFILE SAVED SUCCESSFULLY")


