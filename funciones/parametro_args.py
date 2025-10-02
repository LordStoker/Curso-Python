#forma no óptima de sumar valores (recorriendo lista y sumando cada valor)
# def suma(lista):
#     a = 0;
#     for num in lista:
#         a += num        
#     return a


#forma óptima de sumar valores
def suma_total(nombre, numeros):
    return f'{nombre} la suma de tus números es {sum([*numeros])}'

resultado2 = suma_total('Toomas', [5, 3, 9, 10 , 20])
print(resultado2)

# forma óptima usando el argumento *args.

def suma(nombre, *numeros): #El asterisco indica que puede recibir n cantidad de parámetros. Se debe usar al final. No se pueden añadir más parámetros tras args. 
    return f'{nombre} la suma de tus números es {sum(numeros)}'

resultado = suma("Tomas,", 5, 3, 9, 10 , 20)
print(resultado)