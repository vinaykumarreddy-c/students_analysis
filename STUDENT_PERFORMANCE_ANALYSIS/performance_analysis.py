import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('C:\\Users\\cvina\\Documents\\Pandas\\STUDENT_PERFORMANCE_ANALYSIS\\students.csv')

print(" STUDENT PERFORMANCE ANALYSIS ".center(100, '*'))
print("=" * 100)
print()

print(" STARTING FIRST 5 ROWS OF THE DATASET ".center(100, '-'))
print(df.head())
print("=" * 100)
print()
print()

print(" DATASET INFORMATION ".center(100, '-'))
print(df.info())    
print("=" * 100)
print()
print()

print(" STUDENT SCORE HIGH MARKS ".center(100, '-'))
top_students = df.sort_values(by="Marks", ascending=False).head(5)
print(top_students)
print("=" * 100)
print()
print()

print(" STUDENT SCORES LOW MARKS ".center(100, '-'))
bottom_students = df.sort_values(by="Marks", ascending=True).head(5)
print(bottom_students)
print("=" * 100)
print()
print()

print(" AVERAGE MARKS OF STUDENTS ".center(100, '-'))
average_marks = df.sort_values(by="Marks", ascending=False)['Marks'].mean()
print(average_marks)
print("=" * 100)
print()
print()

print(" THE NULL VALUES IN THE DATASET ".center(100, '-'))
print(df.isnull().sum())
print("=" * 100)
print()
print()

print(" MORE STUDENTS IN THE CITY ".center(100, '-'))
print(df['City'].value_counts())
print("=" * 100)
print()
print()

print(" DIPARTMENT BEST PERFORMED STUDENTS ".center(100, '-'))
best_department = df.groupby('Department')['Marks'].mean().sort_values(ascending=False)
print(best_department)
print("=" * 100)
print()
print()

print(" Create Grades Automatically ".center(100, '-'))
def assign_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80 and marks < 90:
        return 'B'
    elif marks >= 70 and marks < 80:
        return 'C'
    elif marks >= 60 and marks < 70:
        return 'D'
    else:
        return 'F'
df['Grade'] = df['Marks'].apply(assign_grade)
print(df[['Student_ID', 'Name', 'Age', 'City', 'Math', 'Science', 'English', 'Department', 'Marks', 'Grade']])

df.to_csv("std.csv")

