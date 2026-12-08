#Solicitamos el dato al cliente 
cliente=input("Nombre:").strip()
#Solicitamos el dato cantidad
cantidad=int(input("Cantidad:"))
#Solicitamos el precio
precio=float(input("Precio por unidad:"))
#Calcular el subtotal
subtotal=precio*cantidad
#Mostramos el subtotal
print(f"{cliente}|subtotal|{subtotal:.2f}")