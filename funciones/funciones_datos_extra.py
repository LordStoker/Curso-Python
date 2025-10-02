

#Creando función de 3 parámetros
# def frase (nombre, apellido, adjetivo):
#     return f'Hola, {nombre} {apellido}, eres muy {adjetivo}'

#Utilizando keyword arguments
# frase_resultante = frase (adjetivo = "inteligente", nombre= "Tomás", apellido= "Pérez" ) 
# #Se puede forzar el orden de los argumentos para la función, pero deben llevarlos todos. 

# print(frase_resultante)

#Se pueden dar valores por defecto y con valores opcionales
#Si no se pasa el argumento, toma el valor por defecto
def frase (nombre, apellido, adjetivo = 'bobo'):
    return f'Hola, {nombre}, {apellido}, eres muy {adjetivo}'

frase_resultante = frase('Tomás', 'Pérez', adjetivo='inteligente')
print(frase_resultante)
