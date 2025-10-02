
#Promedio de duración
otros_cursos_min = 2.5
otros_cursos_max = 7
otros_cursos_promedio = 4
dalto_curso = 1.5

#Duración de crudos
crudo_promedio = 5
crudo_dalto = 3.5

print("El curso de Dalto dura:")
#Diferencias de duración (ejercicio A)
diferencia_con_min = 100 - round(dalto_curso / otros_cursos_min, 1) * 100
print(f" - un {diferencia_con_min}% menos del curso más corto.")
diferencia_con_max = 100 - round(dalto_curso * 1000 / otros_cursos_max / 10, 1)
print(f" - un {diferencia_con_max}% menos del curso más largo.")
diferencia_con_promedio = 100 - dalto_curso / otros_cursos_promedio * 100
print(f" - un {diferencia_con_promedio}% menos del curso promedio.")
print("--------------------------------------------------")

#Calcular el porcentaje de tiempo vacío (ejercicio B)
porcentaje_vacio = 100 - round(otros_cursos_promedio * 1000 / crudo_promedio / 10, 1)
porcentaje_vacio_dalto = 100 - round(dalto_curso * 1000 / crudo_dalto / 10, 1)
print(f"Un curso promedio elimina un {porcentaje_vacio_dalto}% de tiempo vacío en comparación con el curso de Dalto.")
print(f"Este curso eliminó un {porcentaje_vacio}% de tiempo vacío en comparación con el curso promedio.")
print("--------------------------------------------------")

# Mostrando diferencias si los cursos durasen 10 horas (Ejercicio C)

print(f"Ver 10 horas de este curso equivale a ver {round(otros_cursos_promedio * 100 / dalto_curso / 10, 1)} horas de un curso promedio.")
print(f"Ver 10 horas de otros cursos equivale a ver {round(dalto_curso * 100 / otros_cursos_promedio / 10, 1)} horas de este curso.")
print("--------------------------------------------------")