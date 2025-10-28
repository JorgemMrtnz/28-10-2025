import numpy as np
gravedad = 9.81  # m/s^2
altura = float(input("Ingrese la altura desde la que se deja caer el objeto (en metros): "))
tiempo_caida = np.linspace(0, np.sqrt((2 * altura) / gravedad), num=5)
posiciones = altura - 0.5 * gravedad * tiempo_caida**2
np.diff(posiciones)
velocidades = -gravedad * tiempo_caida
np.mean(velocidades)
print(f"Tiempo: {tiempo_caida} s, Posición: {posiciones} m, Velocidad: {velocidades} m/s")



