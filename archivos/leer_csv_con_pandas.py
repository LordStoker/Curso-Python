import pandas as pd

df = pd.read_csv('archivos\\datos.csv') #names=["name", "age", "last_name", "height"]) #Añade encabezado, provocando que los nombres de las columnas sean la primera  fila. 
df2 = pd.read_csv('archivos\\datos.csv')
# print(df["nombre"]) #Mostramos la columna nombre
print(df);

cadena = '0123456789'
print(cadena[2:5]) #Slicing, se indica desde qué posición hasta que posición se quiere mostrar.Incluye el inicio, no incluye el final.

df_ordenado_ascendente = df.sort_values("edad") #Ordena el DataFrame por la columna edad.
df_ordenado_descendente = df.sort_values("edad", ascending=False) #Ordena el DataFrame por la columna edad de mayor a menor.

#concatenando dos DataFrames
df_concatenado = pd.concat([df, df2])

primer_fila = df.head(1) #Muestra la primera fila del DataFrame
print(primer_fila)

ultima_fila = df.tail(1) #Muestra la última fila del DataFrame
print(ultima_fila)

print(df_concatenado)
# print(df_ordenado_ascendente)
# print(df_ordenado_descendente)

#accediendo a la cantidad de filas y columnmas con shape. 

filas_y_columnas_totales = df.shape
filas_totales, columnas_totales = df.shape
print(f' Hay un total de {filas_totales} filas y {columnas_totales} columnas') #tupla (nfilas, ncolumnas)

#Accediendo a un elemento específico del df con loc. 
elemento_especifico_loc = df.loc[2, "edad"]

#Accediendo a un elemento específico del df con iloc. Usa el índice en ambos elementos
elemento_especifico_iloc = df.iloc[2,1]
print(elemento_especifico_loc)
print(elemento_especifico_iloc)

#Accediendo a todas las filas de una columna.
apellidos = df.iloc[:,2]
print(apellidos)

#Accediendo a todas las columnas de una fila. 
fila2 = df.loc[2,:]
print(fila2)

#Accediendo a filas con edad mayor a 20
mayor_que_30 = df.loc[df["edad"] > 30, :]
print(mayor_que_30)