def convertir(minutos):
    horas = minutos //60
    restante=(horas%100)
    return horas,restante
try:
    minutos = int(input("Escribe los minutos"))
except ValueError:
    print("Error ingresa solo numeros")
else:
    horas,restante=convertir(minutos)
    print(f"horas", horas, "restante", restante)
finally:
    print("Programa finalizado")