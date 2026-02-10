# Ejercicio 11
prome_1 = float(input("Ingrese el promedio 1: "))
prome_2 = float(input("Ingrese el promedio 2: "))
prome_3 = float(input("Ingrese el promedio 3: "))
exa = float(input("Ingresa la nota de los examenes: "))
trafin = float(input("Ingresa la nota de los trabajos finales: "))

tprom = ((prome_1 + prome_2 + prome_3)/3)

porcen= (tprom * 0.55 + exa * 0.30 + trafin * 0.15)
print ("La nota final sera: ", porcen)