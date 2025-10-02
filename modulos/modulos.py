# import modulo_saludar as m_saludar
# saludo = m_saludar.saludar("Tomás")
# print(saludo) #Podemos importar el módulo entero y darle un alias

#O podemos importar sólo la función que queramos del módulo o varias, separadas por comas. 
from modulo_saludar import saludar, saludar_raro #Enrutamiento relativo dentro del mismo directorio.

saludo = saludar("Tomás")
print(saludo)

saludo_raro = saludar_raro("Tomás")
print(saludo_raro)

print(__name__)