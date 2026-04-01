students = [
{"name": " Ana García ", "grade": "8", "status":"aprobado"},
{"name": "pedro lópez", "grade": "4", "status":"DESAPROBADO"},
{"name": "MARÍA FERNÁNDEZ", "grade": "10", "status":"Aprobado"},
{"name": "ana garcía", "grade": "9", "status":"aprobado"},
{"name": None, "grade": "7", "status": "aprobado"},
{"name": "Luis Martínez ", "grade": None, "status":"aprobado"},
{"name": " carlos RUIZ", "grade": "6", "status":"aprobado"},
{"name": "PEDRO LÓPEZ ", "grade": "3", "status":"desaprobado"},
{"name": " ", "grade": "5", "status": "aprobado"},
{"name": "María Fernández", "grade": "7", "status":"APROBADO"},
{"name": "Sofía Torres", "grade": "9", "status":"Aprobado"},
{"name": " sofía torres ", "grade": "8", "status":"aprobado"},
{"name": "Carlos Ruiz", "grade": "6", "status":"APROBADO"},
{"name": "Roberto Díaz", "grade": "absent", "status":"ausente"},
{"name": "roberto díaz", "grade": "", "status":"Ausente"},
{"name": None, "grade": None, "status": None},
{"name": "Laura Méndez", "grade": "7", "status":"aprobado"},
{"name": " laura méndez", "grade": "8", "status":"Aprobado"},
{"name": "GABRIELA RÍOS", "grade": "5", "status":"aprobado"},
{"name": "gabriela ríos ", "grade": "4", "status":"Desaprobado"},
]

def correccion_de_datos(estudiantes):
    lista_corregida = []
    for estudiante in estudiantes:
        if estudiante["name"] == None or estudiante["name"].strip() == "" or estudiante["grade"] == None:
            estudiante.clear()
        elif not str(estudiante["grade"]).isdigit() or int(estudiante["grade"]) <= 0 or int(estudiante["grade"]) > 10:
            estudiante.clear()
        else:
            estudiante["name"] = estudiante["name"].strip().title()
            estudiante["status"] = estudiante["status"].strip().title()
            if estudiante != {}:
                lista_corregida.append(estudiante)
        lista_corregida.sort(key=lambda x: x["name"])
    for estudiante in lista_corregida:
        print(estudiante)