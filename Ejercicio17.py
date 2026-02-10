# Ejercicio 17
print("Colilla de pago")
salario = float(input("Ingresa el salario a pagar: "))
ahorro_prog= float(input("Ingresa el monto ahorrar: "))

eps = (salario * 0.125)
pension = (salario * 0.16)

total_pago = (salario - eps - pension)

print ("Salario total: ", salario)
print ("Su ahorro programado es de: ", ahorro_prog)
print ("Su deduccion de EPS es de: ", eps)
print ("Su deduccion de pension es de: ", pension)
print ("Total a pagar es de : ", total_pago)
