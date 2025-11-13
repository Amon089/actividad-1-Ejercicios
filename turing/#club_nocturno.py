#Club “Noche Estelar” — Acceso + validación documento

#Pedir edad y documento.

#Reglas:

#    Edad ≥ 18 → puede entrar solo si tiene documento.
#    Si la edad < 18 → "Entrada denegada"
#    Si tiene 18 o más pero no tiene documento → "Debe presentar documento"
print("Bienvenido a el Club Noche Estelar")
edad=int(input("que edad tines?"))
if edad<=17 and edad >0:
    print("entrada denegada,eres menor de edad")
elif edad>=18:
    i=str(input("tienes tu documento de identidad contigo? \n (si/no)")).lower()
    if i == "no":
     print("no puedes pasar, no tienes un documento para verificar tu idetidad")
     if i == "si":
        print("bienvenido")
elif edad<=0:
   print("error numero invalido")

