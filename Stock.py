stock = int(input("Stock actual: "))
comprar = int(input("Cantidad a comprar: "))

if comprar <= stock:
    quedan = stock - comprar
    print("Venta hecha. Quedan:", quedan)
    if quedan < 5:
        print("Cuidado, queda poco stock.")
else:
    print("No hay suficiente stock.")
