#Librería “El Saber” — Descuento estudiante + cupón

#Libro cuesta $25.000.

#    Si es estudiante → 15% descuento
#    Si además tiene cupón "LIBRO10" → 10% adicional sobre el valor ya descontado

#Validar:

#    Si no es estudiante, el cupón no aplica.
#    Si ingresa cupón incorrecto, ignorarlo.

#Mostrar total.
print("Bienvenido a la Librería El Saber")
precio_libro = 25000
estudiante= input("eres estudiante? \n (si/no)"). lower()

if estudiante == "si":
    descuento_estudiante = precio_libro * 0.15
    precio_con_descuento = precio_libro - descuento_estudiante
    cupon = input("tienes un cupón? \n (si/no)"). lower()
    
    if cupon == "si":
        codigo_cupon = input("ingresa el código del cupón:").upper()
        if codigo_cupon == "LIBRO10":
            descuento_cupon = precio_con_descuento * 0.10
            total_a_pagar = precio_con_descuento - descuento_cupon
            print(f"El total a pagar con el descuento de estudiante y cupón es: ${total_a_pagar}")
        else:
            print("Cupón incorrecto, no se aplicará ningún descuento adicional.")
            print(f"El total a pagar con el descuento de estudiante es: ${precio_con_descuento}")
    
    else:
        print(f"El total a pagar con el descuento de estudiante es: ${precio_con_descuento}")
elif estudiante == "no":
    print(f"El total a pagar es: ${precio_libro}")