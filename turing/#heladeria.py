#Heladería “Frosty” — Sabor y topping

#Sabores y precios:

#    chocolate → $4.000
#    vainilla → $3.500

#Opcional: topping cuesta $1.000.

#Si el usuario ingresa un sabor que no existe, mostrar "Sabor no disponible".
#Si el sabor es válido, preguntar si quiere topping y calcular total.

print("Bienvenido a Heladeria Frosty")
sabor = input("Elige un sabor (chocolate/vainilla): ").lower()
if sabor == "chocolate":
    precio = 4000
elif sabor == "vainilla":                   
    precio = 3500
else:
    print("Sabor no disponible")
    precio = 0 
if precio > 0:
    topping = input("¿Desea agregar topping por $1.000? (si/no): ").lower()
    if topping == "si":
        precio += 1000
    print(f"El total a pagar es: ${precio}") 
       