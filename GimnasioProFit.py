# Total de puntos
total_puntos = 0 

print("====== MENU DE GYM DIAS ENTRENADOS ======")
S = int(input("¿Cuantas semanas has entrenado?: "))

for i in range(S):

    # Días entrenados de la semana actual
    D = int(input(f"Semana {i+1}: ¿Cuántos días entrenaste?: "))

    puntos_ganados = 0 
    
    # Lógica de las reglas 
    if D >= 5: 
        print("¡FELICIDADES! ¡Ganaste (+10 PUNTOS) esta semana!")
        puntos_ganados = 10 
    elif D >= 3: 
        print("¡Excelente! ¡Ganaste (+5 PUNTOS) esta semana!")
        puntos_ganados = 5
    else: 
        print("¡Buen trabajo! ¡Ganaste (+2 PUNTOS) esta semana!")
        puntos_ganados = 2 
        
    # Resultado de los puntos
    total_puntos = total_puntos + puntos_ganados
    print("----------------------------------------")

# RESULTADO FINAL: SOLO SE IMPRIME EL TOTAL, SIN HACER MAS SUMAS
print(f"\n ¡RESULTADO FINAL! El total de puntos acumulados es: {total_puntos}")