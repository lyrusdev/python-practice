
names = []
grades = []
STUDENT_COUNT = 5
PASSING_GRADE = 7
MIN_GRADE = 0
MAX_GRADE = 10

# Collect names and grades for STUDENT_COUNT students
for i in range(STUDENT_COUNT):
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
            if MIN_GRADE <= grade <= MAX_GRADE:
                is_valid = True
        if not is_valid:
            print(f"Nota inválida ({MIN_GRADE} a {MAX_GRADE}, usa punto decimal)")

    names.append(name_input)
    grades.append(grade)

# Display individual results and accumulate total
print("\n--- Reporte ---")
total = 0.0

for i in range(len(names)):
    print(f"{names[i]}: {grades[i]:.2f}")
    total += grades[i]

# Ranking of students from top to lower
sorted_names = names[:]
sorted_grades = grades[:]
swapped = True
sort_passes_done = 0

print("\n--- Ranking de Estudiantes ---")
while swapped:
    swapped = False

    for i in range(len(sorted_grades) - 1 - sort_passes_done):
        if sorted_grades[i] < sorted_grades[i + 1]:
            sorted_grades[i], sorted_grades[i + 1] = sorted_grades[i + 1], sorted_grades[i]
            sorted_names[i], sorted_names[i + 1] = sorted_names[i + 1], sorted_names[i]
            swapped = True

    sort_passes_done += 1

for i in range(len(sorted_grades)):
    print(f"{i + 1}. {sorted_names[i]} - {sorted_grades[i]:.2f}")

# Summary of students who passed and failed
print("\n--- Conteo de aprobados y reprobados ---")
passed_count = 0
failed_count = 0

for i in range(len(grades)):
    if grades[i] >= PASSING_GRADE:
        passed_count += 1
    else:
        failed_count += 1

print(f"Aprobados: {passed_count} | Reprobados: {failed_count}")

# Calculate the average
average = total / len(grades)
print(f"\nPromedio: {average:.2f}")

# Collect students at or above the rounded average
at_or_above_average_names = []
for i in range(len(grades)):
    # Compare rounded values so eligibility matches the 2-decimal average shown in output
    if round(grades[i], 2) >= round(average, 2):
        at_or_above_average_names.append(names[i])

at_or_above_average_names_text = ", ".join(at_or_above_average_names)
print(f"Estudiantes con nota igual o superior al promedio: {at_or_above_average_names_text}")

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

highest_names_text = ", ".join(highest_names)
lowest_names_text = ", ".join(lowest_names)
print(f"\nMejor nota: {highest_grade:.2f} ({highest_names_text})")
print(f"Peor nota: {lowest_grade:.2f} ({lowest_names_text})")