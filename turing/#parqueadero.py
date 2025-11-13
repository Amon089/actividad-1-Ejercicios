#Parqueadero “RapidCar” — Tarifa escalonada

#Tarifa:

#       0 a 5 horas: $2.000 x hora

#       5 horas: $2.000 x hora + multa fija de $5.000

#Validar horas:

#No permitir números negativos.

#Mostrar valor total.
print("bienvenido al parqueadero rapidcar")
hora= 2000
multa= 5000
tiempo= int(input("ingresa el tiempo que usaste las instalaciones, en horas "))
if tiempo >=0 and tiempo <5:
    print("el total de hotras es:", tiempo*hora)
if tiempo >=5:
    print("el total de horas mas el incrememnto de la multa es:", tiempo*hora+multa)  
elif tiempo<=0:
    print("valor invalido")    