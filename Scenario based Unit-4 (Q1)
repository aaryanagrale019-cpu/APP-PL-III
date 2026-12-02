import numpy as np
import pandas as pd

marks = np.array([85, 72, 90, 65, 88, 95, 78, 82, 60, 91])

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))

students = {
    'Name': ['Amit', 'Rahul', 'Priya', 'Sneha', 'Neha',
             'Rohan', 'Pooja', 'Ankit', 'Kiran', 'Sahil'],
    'Marks': marks
}

df = pd.DataFrame(students)

print("\nStudent Records:")
print(df)

print("\nStudents Scoring More Than 80 Marks:")
print(df[df['Marks'] > 80])
