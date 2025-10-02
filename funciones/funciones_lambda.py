
multiplicar_por_dos = lambda x: x * 2 #Es una función anónima, no tiene nombre. Con esto nos ahorramos el return, definición de nombre, etc. Directamente hace un return


#Equivalente a esto.
# def multiplicar_por_dos(x):
#     return x * 2


print(multiplicar_por_dos(5)) #Llamando a la función lambda. Son útiles para realizar sólo 1 instrucción, pero no para varias. 

#usando filter con una función común.

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#función común que diga si es par o no
def es_par(num):
    if num % 2 == 0:
        return True

numeros_pares = filter(es_par, numeros) #filter recibe una función y una lista. Devuelve los elementos de la lista que cumplen la condición de la función.
print(list(numeros_pares)) #Convertimos el filter a lista para imprimirlo.

#Mismo proceso anterior, pero con función lambda. 

numeros_pares_lambda = filter(lambda num : num % 2 == 0, numeros)
print(list(numeros_pares_lambda)) #Convertimos el filter a lista para imprimirlo.