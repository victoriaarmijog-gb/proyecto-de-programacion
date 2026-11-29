#librerias

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Extracción de datos

datos = np.loadtxt("datos_C_curvaluz_pulsar.csv", delimiter = ",", skiprows = 1)

flujo = np.array(datos[:,1]) #columna 1 -> flujo medido
tiempo = np.array(datos[:,0]) #columna 0 -> tiempo

#reorganización en matriz

matriz_1000x1000_f = flujo.reshape((1000,1000))
matriz_1000x1000_t = tiempo.reshape((1000,1000))

#promedio para reducir el ruido

promedio_fila_flujo = matriz_1000x1000_f.mean(axis=0)
promedio_fila_tiempo = matriz_1000x1000_t.mean(axis=0)

#grafico 1 -> datos promediados

plt.figure(figsize = (8, 4.5))
plt.scatter(promedio_fila_tiempo, promedio_fila_flujo, color = 'pink', label = "a")
#plt.plot(promedio_fila_tiempo, promedio_fila_flujo, color = 'blue', linewidth=2.0, label='f(x) = a exp(-(x - b)**2 / (2 * c **2))')
plt.title("grafico 1")
plt.xlabel('promedio de tiempo')
plt.ylabel('promedio de flujo')
plt.show()

#grafico 2 -> datos en bruto

plt.figure(figsize = (16, 9))
plt.scatter(tiempo, flujo, color = 'green', label = "nn")
#plt.plot(tiempo, flujo, color = 'green', linewidth=2.0)
plt.title("grafico 2")
plt.xlabel('tiempo bruto')
plt.ylabel('flujo bruto')
plt.show()

#Ajuste gaussiano al pulso

def ecuacion (x, a, b, c): #modelo -> gaussiana
    return a * np.exp(-((x-b)**2)/ (2*c**2))

t = promedio_fila_tiempo #eje x
f = promedio_fila_flujo #eje y

maximo = np.max(f)
medio = t[np.argmax(f)]
w = np.clip(f, 0, None)
desviacion = np.sqrt(np.sum(w * (t - medio)**2) / np.sum(w))

popt, pcov = curve_fit(ecuacion, t, f, p0=[maximo, medio, desviacion])
a_opt, b_opt, c_opt = popt
y_model = ecuacion(t, a_opt, b_opt, c_opt)

errores = np.sqrt(np.diag(pcov))

print(f"a (amplitud): {a_opt:.4f} ± {errores[0]:.4f}")
print(f"b (centro): {b_opt:.4f} ± {errores[1]:.4f}")
print(f"c (ancho): {c_opt:.4f} ± {errores[2]:.4f}")

#grafico 3 -> datos plegados
plt.figure(figsize=(8, 4.5))
plt.scatter(t, f, color='purple')
plt.plot(t, y_model, color='r')   
plt.axhline(0, color='black', linestyle='--', linewidth=0.8)
plt.title('grafico 3')
plt.grid(True, linestyle=':', alpha=0.7)

plt.tight_layout()

plt.show()



