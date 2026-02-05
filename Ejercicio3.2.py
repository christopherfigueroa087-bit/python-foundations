"""Programa el producto de matrices usando Python nativo"""



"""datoA=int(input("Ingrese las dimensiones de la matriz"))
for i in range(datoA):
    datoA=int(input(f"Ingrese los numeros: {i+1}\n"))
    matrixA.append(datoA)
print("La matriz es:\n",matrixA)"""



mA=int(input("Ingrese la numero de fila de la matriz A:\n"))
nA=int(input("Ingrese la numero de columnas de la matriz A:\n"))

mB=int(input("Ingrese el numero de fila de la matriz B:\n"))
nB=int(input("Ingrese el numero de columnas de la mtriz B:\n"))

if nA == mB:
    print("Las matrices son de la misma dimension")
    matrixA=[]
    for i in range(mA):
        fila=[]
        for j in range(nA):
            dato=int(input(f"La matriz A:\n [{i}][{j}]"))
            fila.append(dato)
        matrixA.append(fila)

    matrixB=[]
    for i in range(mB):
        fila=[]
        for j in range(nB):
            dato=int(input(f"La matriz B:\n [{i}][{j}]"))
            fila.append(dato)
        matrixB.append(fila)
    
    print("MATRIZ A")
    for fila in matrixA:     
        print(fila)
    print("MATRIZ B")
    for fila in matrixB:
        print(fila)

    c=[]
    for i in range(mA):
        fila=[]
        for j in range(nB):
            suma=0
            for k in range(nA):
                suma += matrixA[i][k] * matrixB[k][j]
            fila.append(suma)
        c.append(fila)
    
    print("El resultado de la multiplicacion de la matriz A y B es: ")
    for fila in c:
        print(fila)

else:
    print("Las matrices no cumple con las dimensiones")


