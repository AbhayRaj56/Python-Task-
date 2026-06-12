# Task 1 : -
"""
Q8. Perform the following List operations: (2 Marks)
• Create a list of 5 student names
• Add 2 more names using append() and insert()
• Remove a name using remove() and delete by index using pop()
• Sort the list alphabetically and print it in reverse order
• Slice the list to print only the first 3 elements
"""
students = ["Rahul", "Priya", "Rohan", "Sneha", "Amit"]
students.append("Anjali")
students.insert(2, "Ravi")
students.remove("Rohan")
students.pop(1)
students.sort()
students.reverse()
print(students)
print(students[:3])


#Task 2 : -
"""
Q9. Perform the following Set and Tuple operations: (2 Marks)
• Create a set of 5 programming languages (include 2 duplicates) — print to show uniqueness
• Create another set of 3 languages and perform: union, intersection, difference
• Create a tuple of 5 city names
• Count occurrences of a city, find its index, and check if a city exists in the tuple
• Try to modify the tuple and handle the error with a proper message
"""
languages = {"Python", "Java", "C++", "Python", "JavaScript"}
print(languages)
other_languages = {"Python", "Ruby", "Go"}
print("Union:", languages.union(other_languages))
print("Intersection:", languages.intersection(other_languages))
print("Difference:", languages.difference(other_languages))
cities = ("Mumbai", "Delhi", "Bangalore", "Mumbai", "Chennai")
print("Occurrences of Mumbai:", cities.count("Mumbai"))
print("Index of Delhi:", cities.index("Delhi"))
print("Is Chennai in cities?", "Chennai" in cities)
try:
    cities[0] = "Pune"
except TypeError as e:
    print("Error: Cannot modify a tuple. Tuples are immutable.")
    
# Task 3 : -
"""
Q10. Perform the following Dictionary operations: (2 Marks)
• Create a dictionary of 3 students: {'name': ..., 'age': ..., 'marks': ...}
• Add a new student and update marks of an existing student
• Delete a student using del and check if a key exists using 'in'
• Loop through the dictionary and print all keys, values, and items
• Convert all student names to a list using dict.keys()
"""
students = {
    "student1": {"name": "Rahul", "age": 20, "marks": 85},
    "student2": {"name": "Priya", "age": 22, "marks": 90},
    "student3": {"name": "Rohan", "age": 19, "marks": 78}
}   
students["student4"] = {"name": "Sneha", "age": 21, "marks": 92}
students["student1"]["marks"] = 88
del students["student2"]
print("Is student2 in students?", "student2" in students)
for key, value in students.items():
    print(f"{key}: {value}")
student_names = list(students.keys())
print("Student names:", student_names)

