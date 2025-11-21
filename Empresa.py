# Preguntar cuántos empleados
cantidad = int(input("¿Cuántos empleados son? "))

for i in range(cantidad):
    print(f"\nEmpleado {i+1}:")
    nombre = input("Nombre: ")

    # Ingresar 3 ventas
    ventas = []
    for j in range(3):
        venta = float(input(f"Venta {j+1}: "))
        ventas.append(venta)

    # Calcular promedio
    promedio = sum(ventas) / 3

    # Determinar calificación
    if promedio >= 6:
        resultado = "Excelente"
    elif promedio >= 3:
        resultado = "Bien"
    else:
        resultado = "Bajo rendimiento"

    # Mostrar resultado
    print(f"\n{nombre}: {resultado}")
