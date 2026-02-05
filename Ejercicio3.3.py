"""Diseña un programa que permita decidir al usuario las dimensiones de una matriz  n  x  m , y calcule 
la suma de las columnas, si alguna sobrepasa la cantidad de 50 debe imprimir qué número de columna es y 
el mensaje "La columna {num} ha excedido la cantidad".
Imprimir para todos los casos la matriz de forma vertical."""

n=int(input("Ingrese la cantidad de columnas:\n"))
m=int(input("Ingrese la cantidad de filas:\n"))

matriz=[]
for i in range(m):
        fila=[]
        for j in range(n):
            dato=int(input(f"La matriz :\n [{i}][{j}]"))
            fila.append(dato)
        matriz.append(fila)

for j in range(n):
    suma=0
    for i in range(m):
        suma+=matriz[i][j]
    
    if suma > 50:
        print(f"la columna {j} ha excedido la cantidad")

for fila in matriz:
     print(fila)
 