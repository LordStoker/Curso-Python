
#Creando sets con función set()
set_de_datos = set(("dato1", "dato2", "dato3")) #Hay que indicarle que al crear el set hay que pasarle una lista como parámetro con sus campos.
#Podemos meter tuplas dentro de sets, pero no listas ni diccionarios, porque son mutables.



#Podemos meter sets dentro de sets con la función frozenset(), que crea un set inmutable, pero no es muy común.
set1 = frozenset(["dato1", "dato2"]), "dato3"
set_con_set = {set1, "dato4"}

print(f'Set con función set(): {set_de_datos}') #Muestra todo el set
print(f'Set con set dentro: {set_con_set}') #Muestra todo el set

#Teoria de conjuntos 

conjunto1 = {1,3,5,7}
conjunto2 = {1,3,7}

#Método para verificar su se trata de un subconjunto.
# resultado = conjunto2.issubset(conjunto1)
# resultado1 = conjunto2 <= conjunto1 #Otra forma de verificar si es subconjunto

#Método para verificar su se trata de un superconjunto.
# resultado = conjunto1.issuperset(conjunto2)
# resultado1 = conjunto1 > conjunto2 #Otra forma de verificar si es superconjunto

#Verificar si hay algún número en común entre ambos conjuntos. Devolverá False si hay números como mínimo 1 coincidencia, True si no los hay.
resultado1 = conjunto2.isdisjoint(conjunto1)



# print(resultado);
print(resultado1);