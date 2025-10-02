
archivo = open("archivos\\texto.txt", encoding="utf-8")

#leer archivo completo
# archivo = archivo.read()
#Leer línea por línea.
#líneas = archivo.readline()

#Leer todas las líneas
líneas = archivo.readlines()

print(líneas)

archivo.close()

