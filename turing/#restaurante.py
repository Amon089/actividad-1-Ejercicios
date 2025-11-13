#Restaurante “El Sabor Colombiano” — Menú + bebida opcional + IVA

#Menú: $12.000

#Opciones bebida:

#    sí → $3.000
#    no → $0

#Luego aplicar IVA del 8% al total final.
#Mostrar valor con IVA incluido.

print("Bienvenido a el sabor Colombiano!")
plato= 12000
bebida= 3000
iva= 0.08
print("======= MENU ======")
menu= int(input("vandeja paisa \n  presiona 1 para ordenar "))
if menu == 1:
    i =input("deseas añadir una bebida a tu compra? \n (si/no)").lower()
if i == "si":
    pedido = bebida + plato
    costo_iva = pedido * iva
    total = pedido + costo_iva
    print("El costo base del pedido es:", pedido)
    print("El costo total del pedido con iva es:",total)
elif i == "no":
    pedido=plato
    costo_iva= pedido*iva
    total=pedido+costo_iva
    print("El costo base del pedido sin iva es:",pedido)
    print("El costo total del pedido con iva es:" ,total)
else:
    print("tus padres son primos? solo es valido \n si y no ")