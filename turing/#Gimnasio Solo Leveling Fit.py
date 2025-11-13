#Gimnasio “Solo Leveling Fit”
#Pedir cuántos días entrenó esta semana.

#≥ 4 días → "¡Excelente disciplina!" + gana 1 punto de energía
#2 o 3 → "Bien, pero puedes dar más"
#0 o 1 → "No aflojes, tú puedes mejorar"
#Mostrar mensaje y si aplica, los puntos ganados.
dias= int(input("cuantos dias entrenaste?"))
puntos= 0
if dias >=4:
    i= puntos +1 * dias - 3
    print("exelente acabas de ganar",i,"puntos")
elif dias >=2 and dias <=3:
    print("bien,pero falta")
        
elif dias >=0 and dias <=1:
    print ("eso es todo lo que puedes dar? eres patetico")
elif dias<0:
    print("cantidad invalida,rectifica la cantidad de dias ")