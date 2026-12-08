with open("Datos.txt", "r", encoding="utf-8") as archivo:
    #Lee solo la primera linea
    primera = archivo.readline()
    print("Primera linea:", repr(primera))
    segundo = archivo.readline()
    print("Segunda linea:", repr(segundo))
    # Lee todo lo que queda y lo devuelve en una solo cadena 
    resto = archivo.read()
    print("Texto restante:", repr(resto))
    # El cursor ya esta al final del archivo 
    print("Lectura al final", repr(archivo.readline()))
    #Regresa el cursor al inicio para leer otra vez
    archivo.seek(0)
    #Recorre las lineas una por una
    for linea in archivo:
        print(linea.rstrip("\n")) 