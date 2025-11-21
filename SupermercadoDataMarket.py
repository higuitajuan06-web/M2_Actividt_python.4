#1. SOLICITAR LA CANTIDAD DE PRODUCTOS (C
cantidad_productos = int(input(" ¿Cuántos productos ingresará al DataMarket?: "))

# 2. INICIALIZAR LAS VARIABLES DE RESULTADO
productos_novencidos = [] 
costo_total = 0.0 

for i in range(cantidad_productos): 
    print(f"\n--- Producto {i+1} de {cantidad_productos} ---")
    
    # 3.1. SOLICITAR DATOS
    nombre = input("Ingrese el nombre: ") 
    precio = float(input("Ingrese el precio: ")) 
    esta_vencido = input("¿Está vencido? (si/no): ").lower() 
    
    if esta_vencido == 'no':
        productos_novencidos.append(nombre)
        costo_total += precio

print("\n" + "="*40)
print("             RESUMEN DATAMARKET ")
print("="*40)

print(f"Productos válidos ingresados: {len(productos_novencidos)}")
print(f"Lista de productos NO vencidos: {productos_novencidos}")
print(f"Costo Total de productos válidos: ${costo_total:.2f}")
print("="*40)