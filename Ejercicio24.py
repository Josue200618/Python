# Ejercicio 24
monto = float(input("Ingrese el monto del préstamo: "))

int_anual = monto * 0.05
int_trimestre = int_anual / 4
int_mes = int_anual / 12
int_total = int_anual * 5

total_pagar = monto + int_total

print("Intereses pagados en un año:", int_anual)
print("Intereses pagados en el tercer trimestre:", int_trimestre)
print("Intereses pagados en el primer mes:", int_mes)
print("Total a pagar incluyendo intereses:", total_pagar)