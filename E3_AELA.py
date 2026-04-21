# AELA
#Ejercicio 3: Calculadora de descuentos en supermercado

compra = float(input("introduce el total de tu compra en quetzales: "))

if compra > 500:
    descuento = compra *0.20
elif compra >=300:
    descuento = compra * 0.15
elif compra >= 100:
    descuento = compra * 0.10
else:
    descuento = 0

total_pagar = compra - descuento

print("total antes del descuento: Q", compra)
print("descuento aplicado: Q", descuento)
print("total a pagar: Q",total_pagar)


