import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('archivos_problemas_graficos\\pedos.csv')

sns.lineplot(x="fecha", y="pedos", data=df)

#Punto de mayor cantidad de pedos
plt.plot("01-05", 6, "o", color="red") #Marcamos un punto específico en el gráfico.

plt.show()