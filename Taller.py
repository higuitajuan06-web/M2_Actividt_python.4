# Constantes
VALOR_HORA = 20000
VALOR_PIEZA = 50000

# Preguntar cuántos vehículos se van a ingresar
n = int(input("¿Cuántos vehículos desea registrar? "))

# Procesar cada vehículo
for i in range(n):
    print(f"\nVehículo {i+1}:")
    horas = int(input("  Ingrese las horas de trabajo: "))
    piezas = int(input("  Ingrese la cantidad de piezas cambiadas: "))

    # Calcular costo
    costo = (horas * VALOR_HORA) + (piezas * VALOR_PIEZA)

    # Determinar complejidad
    if horas > 10 or piezas > 4:
        complejidad = "Compleja"
    else:
        complejidad = "Normal"

    # Mostrar resultados
    print(f" Costo total: ${costo:,}")
    print(f" Complejidad: {complejidad}")
