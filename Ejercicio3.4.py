"""Crea una solución para obtener la matriz identidad
dependiendo de las dimensiones que el usuario introduzca."""

n=int(input("Ingrese el tamaño de la matriz"))

identidad=[]
for i in range(n):
        fila=[]
        for j in range(n):
            if i == j:
                fila.append(1)
            else:
                 fila.append(0)
        identidad.append(fila)

for fila in identidad:
     print(fila)

