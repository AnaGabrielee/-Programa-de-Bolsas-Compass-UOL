students = []
with open('estudantes.csv', 'r') as file:
    for line in file:
        student_data = line.strip().split(',')
        name = student_data[0]
        grades = list(map(int, student_data[1:]))
        
        students.append((name, grades))

for student in sorted(students, key=lambda x: x[0]):
    name, grades = student
    sorted_grades = sorted(grades, reverse=True)
    
    avg = round(sum(sorted_grades[:3]) / 3, 2)
    
    print(f"Nome: {name} Notas: {sorted_grades[:3]} Média: {avg}")