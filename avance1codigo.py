import numpy as np
import matplotlib.pyplot as plt

# Extracción de datos

datos = np.loadtxt("datos_C_curvaluz_pulsar.csv", delimiter = ",", skiprows = 1)

flujo = np.array(datos[:,1])
tiempo = np.array(datos[:,0])

matriz_1000x1000 = flujo.reshape((1000,1000))

promedio_fila = flujo.mean(axis=0)



