#AELA
#4. Programa: Clasificación de tickets de soporte técnico

#Prof. Christian
#Condicionales en Python
# Programa para clasificar un ticket de soporte

area = input("¿En qué area es el problema? (software/hardware/red): "). lower()

# Solicitamos la gravedad del problema
gravedad = input("¿Que tan grave es el problema? (alta/media/baja) : ") . lower()

# Clasificamos el ticket
if area == "software" and gravedad == "alta":
    print("Ticket: Prioridad critica. Escalar a desarroladores senior.")
elif area == "software" and gravedad == "media":
    print("Ticket: Prioridad alta. Resolver en menos de 24 horas.")
elif area == "hardware" and gravedad == "alta":
    print("Ticket: Prioridad critica. Enviar equipo de reparación.")
elif area == "hardware" and gravedad == "media":
    print("Ticket: Prioridad alta. Evaluación remota.")
elif area == "red" and gravedad == "alta":
    print("Ticket: Prioridad critica. Escalar a administradores de red.")
elif area == "red" and gravedad == "media":
    print("Ticket: Prioridad alta. Diagnóstico inmediato.")
else:
    print("Ticket: Prioridad normal. Programar revisión en 48 horas.")


























