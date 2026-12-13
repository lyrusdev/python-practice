
names = []
grades = []
total = 0.0
average = 0.0

for i in range(5):
    name_input = input(f"Nombre del estudiante {i + 1}: ")
    grade_input = float(input(f"Nota de {name_input}: "))
    
    names.append(name_input)
    grades.append(grade_input)

print("\n--- Reporte ---")
for i in range(len(names)):
    print(f"{names[i]}: {grades[i]}")
    total += grades[i]

average = total / len(grades)
print(f"\nPromedio: {average:.2f}")