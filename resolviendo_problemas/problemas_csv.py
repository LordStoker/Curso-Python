
import pandas as pd

df = pd.read_csv('archivos\\datos.csv')

print(df)
#cambiar el tipo de dato de una columna (todos los datos en esa columna)
df['edad'] = df['edad'].astype(str) #Cambiamos el tipo de dato de la columna edad a string.
print(type(df['edad'][0])) 

df['nombre'].replace("Tomás", "Alfredo", inplace=True)#Reemplaza el valor Tomás por Alfredo en la columna nombre.
print(df)

#Eliminar filas con datos vacíos
df = df.dropna()

#Eliminar filas duplicadas
df = df.drop_duplicates()

#Crear un csv con el dataframe resultante con la lógica aplicada. 
df.to_csv('archivos\\datos_limpios.csv', index=False) #index=False para que no añada una columna extra con el índice.