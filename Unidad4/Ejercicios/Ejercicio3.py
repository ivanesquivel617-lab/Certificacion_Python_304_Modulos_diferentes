texto = input("¿Cuantos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"Boletos solicitados{cantidad}")
except ValueError:
    print("Escribe un valor entero")
print("Fin del registro")