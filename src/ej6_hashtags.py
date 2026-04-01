posts = [
    "Arrancando el lunes con energía #Motivación #NuevaSemana",
    "Terminé mi primer proyecto en Python #Python #Programación #OrgullosoDeMi",
    "No puedo creer el final de la serie #SinSpoilers #SerieAdicta",
    "Nuevo video en el canal sobre #InteligenciaArtificial y #Python",
    "Entrenamiento de hoy completado #Fitness #Motivación #NoPainNoGain",
    "Leyendo sobre #InteligenciaArtificial y el futuro del trabajo #Tecnología",
    "Arranqué a estudiar #Programación por mi cuenta #Python #Autodidacta",
    "Finde de lluvia, maratón de series #SerieAdicta #Relax",
    "Workshop de #InteligenciaArtificial en la universidad #Tecnología #Programación"
]

def mostrar_virales(diccionario):
    print("Hashtags Virales:")
    for hashtag in diccionario:
        if diccionario[hashtag] > 1:
            print(f"{hashtag}: {diccionario[hashtag]}")

def contar_hashtags(lista):
    apariciones = {}
    for hashtag in lista:
        if hashtag in apariciones:
            apariciones[hashtag] += 1
        else:
            apariciones[hashtag] = 1
    print(f"Cantidad de hashtags únicos: {len(hashtag)}")
    mostrar_virales(apariciones)

def buscar_hashtags(posteos):
    hashtags = []
    for post in posteos:
        palabras = post.split()
        for palabra in palabras:
            if "#" in palabra:
                hashtags.append(palabra)
    contar_hashtags(hashtags)