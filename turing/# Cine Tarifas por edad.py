# Cine La Estrella — Tarifas por edad
#Pedir la edad del cliente:

#Edad	Precio
#< 5 años	Entrada gratis
#5 a 11	$5.000
#12 a 59	$8.000
#≥ 60	$4.000 (descuento adulto mayor)
#Mostrar el precio.
#Si la edad es negativa, mostrar error.

print("hola!, bienvenido a cine la estrella")
edad= int(input("ingrese su edad"))
if edad >=1 and edad <5:
    print("entrada gratis!!")
    
elif edad >5 and edad <11:
    print("tu entrada cuenta 5.000")
elif edad >12 and edad <59:
    print ("tu entrada cuenta 8.000")       
elif edad >=60:
    print ("tu entrada cuenta 4.000")
elif edad <=0:
    print("error rectifica la edad ingresada ")    