#Creando función que suma números
def suma_dos():
    #inicio de bucle
    while True:
        #Pedimos números
        a = input("Número 1: ")
        b = input("Número 2: ")
        #Intentamos convertir a y b a enteros y sumarlos
        try:
            return int(a) + int(b)
        #Si no se puede convertir, mostramos un mensaje de error y volvemos a pedir los números
        except ValueError as e:
            print("Debes ingresar números")
            print(f'ERROR: {e}')
        finally:
            print("Fin de la operación")

print(suma_dos())