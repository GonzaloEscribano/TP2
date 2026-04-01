playlist = [
    {"title": "Bohemian Rhapsody", "duration": "5:55"},
    {"title": "Hotel California", "duration": "6:30"},
    {"title": "Stairway to Heaven", "duration": "8:02"},
    {"title": "Imagine", "duration": "3:07"},
    {"title": "Smells Like Teen Spirit", "duration": "5:01"},
    {"title": "Billie Jean", "duration": "4:54"},
    {"title": "Hey Jude", "duration": "7:11"},
    {"title": "Like a Rolling Stone", "duration": "6:13"}
]

def sumar_duraciones(playlist):
    total_canciones = 0
    for cancion in playlist:
        duracion = cancion["duration"].split(":")
        minutos, segundos = int(duracion[0]), int(duracion[1])
        duracion_segundos = minutos * 60 + segundos
        total_canciones += duracion_segundos
        
    minutos_totales = total_canciones // 60
    segundos_totales = total_canciones % 60
    print(f"Duración Total: {minutos_totales} minutos y {segundos_totales} segundos")