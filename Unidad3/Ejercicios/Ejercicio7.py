"""Demuestra como crear, verificar y eliminar unarchivo de prueba"""
import os 
from tempfile import TemporaryDirectory
# Crear una carpeta temporalque se limpia al salir bloque with
with TemporaryDirectory() as carpeta: 
    #Construye la ruta de borrador.txt dentro de la carpeta temporal
    ruta=os.path.join(carpeta,"borrador.txt")
    # El modo x crea un archivo nuevo y evita sobreescribirlo
    with open(ruta,"x", encoding="utf-8") as archivo:
        archivo.write("Prueba de eliminacion")
        #exist() comprueba si la ruta existe e isfile() compueba si el archivo existe
    print("Existe", os.path.exists(ruta))
    print("Es archivo", os.path.isfile(ruta))
    #El bloque with open() ya cerro el archivo ahora ya se puede eliminar
    os.remove(ruta)
    print("A un existe", os.path.exists(ruta))