import numpy as np
data_type = [('name', 'S15'), ('class', int), ('height', float)]
students_details = [('Bella', 5, 50.5), ('Mia', 6, 52.5), ('Sophie', 7, 45.10), ('Layla', 7, 47.11)]
students = np.array(students_details, dtype=data_type)
print("Original array:")
print(students)
print("Sort by height:")
print(np.sort(students, order='height'))
print(type(data_type))
print(np.dtype(data_type))
new_data_type = np.array(data_type, dtype=object).reshape(6, 1)
print(new_data_type)