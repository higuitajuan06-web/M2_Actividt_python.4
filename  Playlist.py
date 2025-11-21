# Preguntar cuántas canciones ingresará el usuario
n = int(input("¿Cuántas canciones deseas ingresar? "))

generos = []  # Lista vacía para guardar los géneros

# Ingresar cada género musical
for i in range(n):
    genero = input(f"Ingrese el género musical de la canción {i+1}: ")
    generos.append(genero)

# Mostrar los géneros ingresados
print("\nLos géneros ingresados son:")
for i in generos:
    print("-", i)

