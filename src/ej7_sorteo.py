import random as r

def amigos_al_azar(nombres):
    amigos_imaginarios = {}
    nombres = nombres.split(",")
    amigos_para_asignar = r.sample(nombres, len(nombres))
    
    for nombre in nombres:
        while True:
            if nombre.casefold() != amigos_para_asignar.casefold():
                
    for persona in amigos_imaginarios:
        print(f"{persona} es amigo de {amigos_imaginarios[nombre]}")

participantes = input("Ingrese los nombres separados por coma (mínimo 3): ")

if len(participantes) >= 3:
    amigos_al_azar(participantes)
else:
    print("Personas insuficientes")