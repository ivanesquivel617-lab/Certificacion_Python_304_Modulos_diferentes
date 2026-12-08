#Ejemplo con x crear un archivo nuevo, si el archivo ya existe genera un error
def crear_archivo():
    try:
        nombre=input("Ingresa tu nombre:")
        grupo=input("Ingresa tu grupo:")
        promedio=input("Ingresa tu promedio:")
        with open("Datos.txt","x", encoding="utf-8") as archivo:
            archivo.write(f"{nombre}\n")
            archivo.write(f"{grupo}\n") 
            archivo.write(f"{promedio}\n") 
        print("Archivo creado")
    except FileExistsError:
        print("El archivo ya existe")
def leer_archivo():
    with open("Datos.txt", "r", encoding="utf-8") as archivo:
        archivo.seek(0)
        for linea in archivo:
            print(linea.rstrip("\n")) 
print("1.Crear archivo")
print("2.Leer archivo")
opcion=int(input("Introduce tu opcion (1/2)"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()