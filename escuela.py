# Preguntar cuántos estudiantes hay
num_estudiantes = int(input("¿Cuántos estudiantes hay?: "))

# Recorrer cada estudiante
for i in range(1, num_estudiantes + 1):
    print(f"\n Estudiante {i}:")
    
    # Pedir las 3 notas
    nota1 = float(input("Ingrese la nota 1 (0.0 a 5.0): "))
    nota2 = float(input("Ingrese la nota 2 (0.0 a 5.0): "))
    nota3 = float(input("Ingrese la nota 3 (0.0 a 5.0): "))

    # Calcular el promedio
    promedio = (nota1 + nota2 + nota3) / 3

    # Mostrar promedio y resultado
    print(f"Promedio: {promedio:.2f}")

    if promedio >= 3.0:
        print("Resultado: Aprobado ")
    else:
        print("Resultado: Reprobado ")