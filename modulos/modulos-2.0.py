
# import funciones_buenas.saludar as m_saludar
import sys
#Muestra las rutas donde Python busca los módulos.

sys.path.append('C:\\Users\\tomas.perez\\Desktop\\Curso Python\\funciones_buenas')

print(sys.path) 
import saludar as m_saludar

print(m_saludar.saludar("Tomás"))