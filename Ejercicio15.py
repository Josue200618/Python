# Ejercicio 15

print("Factura electronica")
venta = float (input("Ingrese el monto: "))
iva = (venta * 0.19)
total= (venta + iva)
print("IVA a pagar: ", iva)
print("Total a pagar: ", total)

pago= float (input("Dinero recibido (solo efectivo): "))
cambio= (pago - total)
print("Su cambio es de: ", cambio)