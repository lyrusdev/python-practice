
names = []
grades = []

# Collect names and grades for 5 students
for i in range(5):
    # Ensure the student name is not empty
    name_input = input(f"Nombre del estudiante {i + 1}: ").strip()
    while name_input == "":
        name_input = input(f"Nombre del estudiante {i + 1}: ").strip()

    # Validate that the grade is a valid number
    is_valid = False
    while not is_valid:
        grade_input = input(f"Nota de {name_input}: ").strip()

        if grade_input.replace(".", "", 1).isdigit():
            grade = float(grade_input)
            if grade >= 0 and grade <= 10:
                is_valid = True
        if not is_valid:
            print("Nota inválida")

    names.append(name_input)
    grades.append(grade)

# Display individual results and accumulate total
total = 0.0

print("\n--- Reporte ---")
for i in range(len(names)):
    print(f"{names[i]}: {grades[i]}")
    total += grades[i]

# Calculate the average
average = total / len(grades)

# Find the highest and lowest grades and who got them
highest_names = []
highest_grade = grades[0]
lowest_names = []
lowest_grade = grades[0]

for i in range(len(grades)):
    if grades[i] > highest_grade:
        highest_grade = grades[i]
    if grades[i] < lowest_grade:
        lowest_grade = grades[i]

for i in range(len(grades)):
    if highest_grade == grades[i]:
        highest_names.append(names[i])
    if lowest_grade == grades[i]:
        lowest_names.append(names[i])

print(f"\nPromedio: {average:.2f}")

highest_names_text = ", ".join(highest_names)
lowest_names_text = ", ".join(lowest_names)
print(f"Mejor nota: {highest_grade:.2f} ({highest_names_text})")
print(f"Peor nota: {lowest_grade:.2f} ({lowest_names_text})")