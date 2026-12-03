
costo = 30
print("Control de pagos")
nombre = input("Ingresa tu nombre: ")
monto =int(input("Ingresa el monto en dólares: "))
if monto >= costo:
    vuelto = monto - costo
    print("¡Felicidades " + nombre + "! Estás solvente.")
    print("Tu vuelto es de: " +(vuelto) + " dólares.")
else:
    falta = costo - monto
    print("Estatus: Deudor.")
    print("Te hacen falta " + (falta) + " dólares para completar el pago.")
