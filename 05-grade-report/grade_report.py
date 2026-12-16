
names = []
grades = []
total = 0.0
average = 0.0

# Collect names and grades for 5 students
for i in range(5):
    # Ensure the student name is not empty
    name_input = input(f"Nombre del estudiante {i + 1}: ").strip()
    while name_input == "":
        name_input = input(f"Nombre del estudiante {i + 1}: ").strip()
            
    is_valid = False
    while not is_valid:
        grade_input = input(f"Nota de {name_input}: ").strip()
        # Validate that the grade is a valid number between 0 and 10
        if grade_input.replace(".", "", 1).isdigit():
            grade = float(grade_input)
            if grade >= 0 and grade <= 10:
                is_valid = True
        if not is_valid:
            print("Nota inválida")
    
    names.append(name_input)
    grades.append(grade)    

# Display individual results and accumulate total
print("\n--- Reporte ---")
for i in range(len(names)):
    print(f"{names[i]}: {grades[i]}")
    total += grades[i]
    
# Calculate and display the final average
average = total / len(grades)
print(f"\nPromedio: {average:.2f}")