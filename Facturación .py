# Inicialización de la variable acumuladora.
TOTAL_GENERAL = 0 

# Entrada de la cantidad total de facturas.
cantidad_factura = int(input("¿Cuantas facturas deseas agregar?: "))

for i in range(cantidad_factura):
    
    print(f"\n---Factura {i + 1}---")
    cliente = input("Ingrese el nombre del cliente: ")
    valor = float(input("Ingrese el valor de la factura: "))
    tipo = input("Dame tu tipo (premium o normal): ").lower() 
    
    if tipo == "normal":
        valor_final = valor * 0.95
        TOTAL_GENERAL += valor_final
        print(f" Factura {i + 1} === Tipo: Normal (5% desc.) === Total: ${valor_final:.2f}")

    elif tipo == "premium":
        valor_final = valor * 0.90
        TOTAL_GENERAL += valor_final
        print(f" Factura {i + 1} === Tipo: Premium (10% desc.) === Total: ${valor_final:.2f}")

    else:
        print("Tipo de cliente no reconocido. Esta factura no se ha descontado ni sumado.")
        print(f" Factura {i + 1} === Tipo: No Válido (0% desc.) === Total a Pagar: ${valor:.2f}")

print("\n---------------------------------------------")
print("_-_-_-_ RESUMEN TOTAL DE FACTURAS _-_-_-_")
print(f"EL VALOR TOTAL NETO DE TODAS LAS FACTURAS ES: ${TOTAL_GENERAL:.2f}")
print("---------------------------------------------")