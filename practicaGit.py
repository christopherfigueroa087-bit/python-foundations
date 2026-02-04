"""Escribe un programa que reciba una entrada 
cualquiera e imprima únicamente si es de tipo 
entero y que al finalizar imprima el mensaje 
"Fin de la ejecución"."""

entrada=input("Ingrese lo que usted guste:\n")

try:
    numero=int(entrada)
    print("Es un valor de tipo entero")
except ValueError:
    print("No es un valor de tipo entero")
finally:
    print("FIN DE LA EJECUCION")

print("Hola")