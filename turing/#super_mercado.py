#Supermercado “AhorroMax” — Descuentos y envío

#Cada producto cuesta $2.000.

#Reglas:

#        30 unidades → 15% descuento

#        10 unidades → 5% descuento

#    Si el total después del descuento es < $50.000 → agregar $5.000 de envío

#Calcular total final.
print("bienvenido al supermercado AhoraMax")
valor = 2000
cantidad = float(input("que cantidad deseas comprar?"))

if cantidad <= 0:
    print("error, rectifique la cantidad ingresada")
elif cantidad >= 30:  # ← PRIMERO: verificar el descuento mayor
    sub_total = valor * cantidad
    descuento = sub_total * 0.15
    total = sub_total - descuento
    if total <= 50000:
        print("tu valor a pagar es con el domicilio es:", total + 5000)
    else:
        print("tu valor a pagar es", total)
elif cantidad >= 10:  # ← DESPUÉS: verificar el descuento menor
    sub_total = valor * cantidad
    descuento = sub_total * 0.05
    total = sub_total - descuento
    if total <= 50000:
        print("tu valor a pagar es con el domicilio es:", total + 5000)
    else:
        print("tu valor a pagar es", total)
else:  # ← Opcional: cantidades 0 < cantidad < 10
    sub_total = valor * cantidad
    if sub_total <= 50000:
        print("tu valor a pagar es con el domicilio es:", sub_total + 5000)
    else:
        print("tu valor a pagar es", sub_total)
