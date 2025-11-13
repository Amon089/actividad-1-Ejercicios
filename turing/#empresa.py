#Empresa “TecnoPlus” — Evaluación compuesta

#El usuario ingresa dos notas (0.0 - 5.0):

#    Prueba técnica (70%)
#    Prueba lógica (30%)

#Cálculo: nota_final = (tecnica * 0.7) + (logica * 0.3)

#Condiciones:

#    nota_final ≥ 3 → “Aprobado”
#    2 ≤ nota_final < 3 → “Revisión”
#    < 2 → “Reprobado”

#Validar que las notas estén en rango.

print("====bienvenido a TecnoPlus====")
print("====recuerda que:==== \n la prueba logica tiene un valor de 30% \n la prueba tecnica tiene un valor de 70%")
print("====por favor ingresa tus notas====")
tecnica=float(input("ingresa tu nota de la prueba logica"))
logica= float(input("ingresa tu nota de la prueba tecnica"))
if not (0.0 <= tecnica <= 5.0) or not (0.0 <= logica <= 5.0):
    print ("estas fuera del rango, rectifica las notas ingresadas")
else:
    nota_final = tecnica * 0.7 + logica * 0.3
    print(f"Nota final: {round(nota_final,2)}")
    if nota_final >= 3:
        print("Aprobado")
    elif nota_final >= 2:
        print("Revisión")
    else:
        print("Reprobado")
