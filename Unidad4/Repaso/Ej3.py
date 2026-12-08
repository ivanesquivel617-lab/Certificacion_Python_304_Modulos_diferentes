"""Generando una excepcion Ivan Esquivel Moreno"""
def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print("Error de valor:", error)
    except ZeroDivisionError:
        print("No se puede dividir entre cero")
    return None
print(repartir(20, "5"))
print(repartir(20, "0"))
print(repartir(20, "5.5"))