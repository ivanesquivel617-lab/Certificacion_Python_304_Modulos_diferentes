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
        else:
            print("Rechazada por cantidad fuera de rango")

    finally:
        print("Fin del intento")

print("Total de piezas:", total_piezas)
print("Entradas aceptadas:", entradas_aceptadas)