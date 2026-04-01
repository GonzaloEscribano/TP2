rounds = [
{
    'theme': 'Entrada',
    'scores': {
        'Valentina': {'judge_1': 8, 'judge_2': 7,
        'judge_3': 9},
        'Mateo': {'judge_1': 7, 'judge_2': 8,
        'judge_3': 7},
        'Camila': {'judge_1': 9, 'judge_2': 9,
        'judge_3': 8},
        'Santiago': {'judge_1': 6, 'judge_2': 7,
        'judge_3': 6},
        'Lucía': {'judge_1': 8, 'judge_2': 8,
        'judge_3': 8},
        }
    },
    {
    'theme': 'Plato principal',
    'scores': {
        'Valentina': {'judge_1': 9, 'judge_2': 9,
        'judge_3': 8},
        'Mateo': {'judge_1': 8, 'judge_2': 7,
        'judge_3': 9},
        'Camila': {'judge_1': 7, 'judge_2': 6,
        'judge_3': 7},
        'Santiago': {'judge_1': 9, 'judge_2': 8,
        'judge_3': 8},
        'Lucía': {'judge_1': 7, 'judge_2': 8,
        'judge_3': 7},
        }
    },
    {
    'theme': 'Postre',
    'scores': {
        'Valentina': {'judge_1': 7, 'judge_2': 8,
        'judge_3': 7},
        'Mateo': {'judge_1': 9, 'judge_2': 9,
        'judge_3': 8},
        'Camila': {'judge_1': 8, 'judge_2': 7,
        'judge_3': 9},
        'Santiago': {'judge_1': 7, 'judge_2': 7,
        'judge_3': 6},
        'Lucía': {'judge_1': 9, 'judge_2': 9,
        'judge_3': 9},
        }
    },
    {
    'theme': 'Cocina internacional',
    'scores': {
        'Valentina': {'judge_1': 8, 'judge_2': 9,
        'judge_3': 9},
        'Mateo': {'judge_1': 7, 'judge_2': 6,
        'judge_3': 7},
        'Camila': {'judge_1': 9, 'judge_2': 8,
        'judge_3': 8},
        'Santiago': {'judge_1': 8, 'judge_2': 9,
        'judge_3': 7},
        'Lucía': {'judge_1': 7, 'judge_2': 7,
        'judge_3': 8},
        }
    },
    {
    'theme': 'Final libre',
    'scores': {
        'Valentina': {'judge_1': 9, 'judge_2': 8,
        'judge_3': 9},
        'Mateo': {'judge_1': 8, 'judge_2': 9,
        'judge_3': 8},
        'Camila': {'judge_1': 7, 'judge_2': 7,
        'judge_3': 7},
        'Santiago': {'judge_1': 9, 'judge_2': 9,
        'judge_3': 9},
        'Lucía': {'judge_1': 8, 'judge_2': 8,
        'judge_3': 7},
        }
    }
]

def buscar_ganador_ronda(tabla_ronda):
    ganador_act = ""
    puntos_act = 0
    for competidor in tabla_ronda.items():
        if competidor[1] > puntos_act:
            ganador_act = competidor[0]
            puntos_act = competidor[1]
    return ganador_act

def actualizar_tabla(tabla, tabla_ronda):
    for competidor in tabla_ronda.items():
        if competidor[0] in tabla:
            tabla[competidor[0]]["puntaje_total"] += competidor[1]
            if competidor[1] > tabla[competidor[0]]["mejor_ronda"]:
                tabla[competidor[0]]["mejor_ronda"] = competidor[1]

def calcular_promedio(tabla, cant_rondas):
    for competidor in tabla.items():
        tabla[competidor[0]]["promedio_rondas"] =  round(tabla[competidor[0]]["puntaje_total"] / cant_rondas, 2)

def imprimir_tabla(tabla):
    print("Competidor | Puntos | Rondas Ganadas | Mejor Ronda | Promedio Puntos/Ronda")
    for competidor in sorted(tabla.items(), key=lambda x: x[1]["puntaje_total"], reverse=True):
        print(f'''{competidor[0]:<10} | {competidor[1]["puntaje_total"]:^6} | {competidor[1]["rondas_ganadas"]:^14} | {competidor[1]["mejor_ronda"]:^11} | {competidor[1]["promedio_rondas"]:^21}''')

def recorrer_rondas(tabla, rounds):
    cant_rondas = 0
    for ronda in rounds:
        cant_rondas += 1
        print(f'''
---------- RONDA {cant_rondas} ----------
              ''')
        tabla_ronda = {}
        for competidor in ronda["scores"].items():
            puntaje_actual = 0
            for juez in competidor[1].values():
                puntaje_actual += juez
            tabla_ronda[competidor[0]] = puntaje_actual
        nombre = buscar_ganador_ronda(tabla_ronda)
        if nombre in tabla:
            tabla[nombre]["rondas_ganadas"] += 1
        actualizar_tabla(tabla, tabla_ronda)
        calcular_promedio(tabla, cant_rondas)
        imprimir_tabla(tabla)
        print(f'''
Ganador/a: {nombre}''')

def iniciar_tabla(rounds):
    tabla = {}
    for competidor in rounds[0]["scores"]:
        tabla[competidor] = {"puntaje_total" : 0, "rondas_ganadas" : 0, "mejor_ronda" : 0, "promedio_rondas" : 0}
    recorrer_rondas(tabla, rounds)