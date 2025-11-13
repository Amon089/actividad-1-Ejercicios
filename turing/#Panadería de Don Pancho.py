#Panadería de Don Pancho — Descuentos por cantidades
# La panadería de Don Pancho vende pan a $300 cada uno.

#Reglas:

#Si compra más de 20 panes → 10% descuento
#Si compra más de 50 panes → 20% descuento
#Si ingresa una cantidad negativa, mostrar "Cantidad inválida"
#Calcular y mostrar el total.
print("hola, bienvenido a panaderia don pacho \n cada pan cuenta $300")
valor= 300 
cantidad= int(input("cuantos panes te damos?"))
if cantidad >20 and cantidad <=50:
  i=  cantidad+valor #* 0.10
  total= cantidad-valor# - i
  print("el total de tu compra con el 10% de descueto es:", total)
elif cantidad >50:
  i= cantidad*valor *0.20
  total= cantidad*valor - i
  print("el total de tu compra con el 20% de descueto es:", total)
elif cantidad >0 and cantidad <21:
  print(cantidad * valor)
elif cantidad <0:
  print("cantidad ivalida")