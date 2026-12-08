"""Intentar eliminar un archivo y avisa si el archivo existe"""
import os
try:
    #Busca el archivo en la carpeta de trabajo he intenta eliminarlo
    os.remove("borrador.txt")
except FileExistsError:
    print("El archivo ya no xiste")