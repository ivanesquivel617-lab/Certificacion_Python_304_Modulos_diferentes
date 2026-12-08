"""Generando una excepcion Ivan Esquivel Moreno"""
entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0
for texto in entradas:
    try:
        numero = int(texto)
    except ValueError:
        print("Rechazada por formato")
    else:
        if 1 <= numero <= 100:
            print("Aceptada")
            total_piezas += numero
            entradas_aceptadas += 1