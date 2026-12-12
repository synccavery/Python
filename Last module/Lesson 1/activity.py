import numpy as np

data_type = [("name","S15"),("class",int),("height",float)]

student_details = [
    ("James",10,48.5),
    ("John",12,50.2),
    ("Jill",11, 49.5),
    ("Jack",10,47.8)
]

students = np.array(student_details, dtype=data_type)
print("Original Array: ",students)

print("Sort by Height")
print(np.sort(students, order='height'))