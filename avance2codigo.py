import numpy as np
import matplotlib.pyplot as plt

# Extracción de datos

datos = np.loadtxt("datos_C_curvaluz_pulsar.csv", delimiter = ",", skiprows = 1)

flujo = np.array(datos[:,1])
tiempo = np.array(datos[:,0])

matriz_1000x1000_f = flujo.reshape((1000,1000))
matriz_1000x1000_t = tiempo.reshape((1000,1000))

promedio_fila_flujo = matriz_1000x1000_f.mean(axis=0)
promedio_fila_tiempo = matriz_1000x1000_t.mean(axis=0)

plt.figure(figsize = (8, 4.5))
plt.scatter(promedio_fila_tiempo, promedio_fila_flujo, color = 'pink', label = "a")
#plt.plot(promedio_fila_tiempo, promedio_fila_flujo, color = 'blue', linewidth=2.0, label='f(x) = a exp(-(x - b)**2 / (2 * c **2))')
plt.title("grafico 1")
plt.xlabel('promedio de tiempo')
plt.ylabel('promedio de flujo')
plt.show()

plt.figure(figsize = (16, 9))
plt.scatter(tiempo, flujo, color = 'green', label = "nn")
#plt.plot(tiempo, flujo, color = 'green', linewidth=2.0)
plt.title("grafico 2")
plt.xlabel('tiempo bruto')
plt.ylabel('flujo bruto')
plt.show()



