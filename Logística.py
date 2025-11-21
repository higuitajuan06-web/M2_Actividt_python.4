normal = 0
express = 0 
urgent = 0 

# Pedir al usuario la cantidad de paquetes a ingresar
paquete_ingresado = int(input("¡¡Ingresa cantidad de paquetes!!: "))

for i in range(paquete_ingresado):
    tipo_paquete = input(f"Paquete {i + 1}: Ingresa el tipo (normal/express/urgente): ").lower()

    if tipo_paquete == "normal":
        normal += 1
    elif tipo_paquete == "express":
        express += 1
    elif tipo_paquete == "urgente":
        urgent += 1
    else: 
        print("Tipo de paquete. NO Reconocido, No se ha contado")

print("\n--- RESUMEN DE PAQUETES ---")
print("Paquetes Normales:", normal)
print("Paquetes Express:", express)
print("Paquete Urgent:", urgent)