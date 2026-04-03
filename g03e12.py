#Ingresar la lluvia caída en milímetros para cada día de la semana. Mostrar al final el total de lluvia caída y la cantidad de días que no llovió.

print ("LLUVIA SEMANAL")
lluvia_total = 0
sin_lluvia = 0

for lluvia in range (1, 8):
        dia = float(input(f"Ingresar lluvia caida en milimetros dia {lluvia}: " ))
        
        lluvia_total = dia + lluvia_total
        
        if dia == 0: 
                sin_lluvia = sin_lluvia + 1
       
         
                

print (f"Lluvia total de la semana {lluvia_total} milimetros")
print (f"Dia totales que no llovio: {sin_lluvia}")
        
        

