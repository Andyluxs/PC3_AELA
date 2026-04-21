#AELA
#Ejercicio 1: Sistema de clasificación de temperatura

# Solicitamos la temperatura del usuario
temperatura = float(input("Ingrese la temperatura actual en grados celsius: "))

if temperatura > 35:
    print("Alerta: calor extremo")
elif temperatura >= 26:
    print("hace calor")
elif temperatura >=16:
    print("clima agradable")
elif temperatura >= 6:
    print("hace frio")
else:
    print("Alerta: frio extremo")

























