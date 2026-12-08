#Guardar el texto "Teclado" en la variable producto
producto="Teclado"
#Declaramos la variable precio y le asignamos 83.30
precio=83.30
#Declaramos la variable total
total=precio*3
#Declaramos la variable descuento
descuento=0.15
des=total*descuento
#Mostramos el resultado en pantalla 
print(f"{producto}:${total:.2f}")
#Mostramos el resultado en pantalla con f-String y .format
print("{}:${:.2f}".format(producto,total))
print("Descuento", format (descuento,".0%"))
print("{}:${:.2f}".format(producto,des))