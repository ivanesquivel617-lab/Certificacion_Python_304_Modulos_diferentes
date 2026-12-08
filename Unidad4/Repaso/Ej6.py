from Edades import validar_edad

for edad in (0, 120, 121):
    try:
        print(validar_edad(edad))

    except ValueError as error:
        print(error)