"""Generando una excepcion Ivan Esquivel Moreno"""
def convertir(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Dato inválido")
    else:
        print("Metros:", centimetros / 100)
convertir("250")
convertir("dos")