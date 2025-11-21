#Preguntar cuántas películas hay
n = int(input("¿Cuántas películas hay? "))

#Crear una lista para guardar las clasificaciones
peliculas = []

#Pedir la duración de cada película
for i in range(n):
    duracion = int(input(f"Duración de la película {i+1} (en minutos): "))
    
    #Clasificar según la duración
    if duracion < 100:
        tipo = "Corta"
    elif 100 <= duracion <= 150:
        tipo = "Media"
    else:  # duracion > 150
        tipo = "Larga"
    
    #Guardar en la lista como una tupla (duración, tipo)
    peliculas.append((duracion, tipo))

#Mostrar la lista final
print("\nListado de películas:")
for i, (duracion, tipo) in enumerate(peliculas, start=1):
    print(f"Película {i}: {duracion} min → {tipo}")
