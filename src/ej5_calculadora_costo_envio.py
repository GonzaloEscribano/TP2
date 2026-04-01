precios = {
    "hasta_1kg" : ({"Local" : 500}, {"Regional" : 1000}, {"Nacional" : 2000}),
    "entre_1y5kg" : ({"Local" : 1000}, {"Regional" : 2500}, {"Nacional" : 4500}),
    "mas_de_5kg" : ({"Local" : 2000}, {"Regional" : 5000}, {"Nacional" : 8000})
}

def procesar_info(peso, zona):
    if 0 < peso <= 1:
        for precio in precios["hasta_1kg"]:
            if zona in precio:
                print(f"Precio Total: {precio}")
            else:
                print("Zona no válida")
    elif 1 < peso <= 5:
       for precio in precios["entre_1y5kg"]:
            if zona in precio:
                print(f"Precio Total: {precio}")
            else:
                print("Zona no válida")
    elif peso > 5:
        for precio in precios["mas_de_5kg"]:
            if zona in precio:
                print(f"Precio Total: {precio}")
            else:
                print("Zona no válida")
    else:
        print("Peso no válido")

def recibir_info():
    peso = float(input("Ingrese el peso del pedido: "))
    zona = input("Ingrese la zona donde entregar (local/regional/nacional): ").capitalize()
    procesar_info(peso, zona)