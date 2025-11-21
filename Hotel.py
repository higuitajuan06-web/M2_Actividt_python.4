# Creamos las 2 variables necesarias (CONTADORES)
habitacion_libre = 0 
habitacion_ocupada = 0
list_libres = []
# Preguntar ahora a el usuario cuantas habitaciones hay 
total_habitaciones = int(input("¿Cuantas habitaciones hay?: ")) 

for i in range(total_habitaciones):
    print(f"\n--- Habitación {i + 1} de {total_habitaciones} ---")

    num_habitacion = int(input("Ingrese el número de la habitación (ej: 101): "))
    esta_ocupada = input("¿Está ocupada? (sí/no): ").lower() 
    
    if esta_ocupada == "si":
        habitacion_ocupada += 1
    elif esta_ocupada == "no":
        habitacion_libre += 1

print("-----HABITACIONES DISPONIBLE O NO DISPONIBLES-----")
print(f"Hay {habitacion_libre} habitacion libres y {habitacion_ocupada} habitacion ocupadas") 