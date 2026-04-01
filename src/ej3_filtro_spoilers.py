review = """La película sigue a un grupo de astronautas que 
viajan a Marte
en una misión de rescate. El capitán Torres lidera al equipo 
a través
de tormentas solares y fallos en el sistema de navegación. Al 
llegar
a Marte descubren que la base está abandonada y los 
suministros
destruidos. Torres decide sacrificar la nave nodriza para 
salvar
al equipo y logran volver a la Tierra en una cápsula de 
emergencia.
El final revela que Torres sobrevivió gracias a un pasaje 
secreto."""

def buscar_spoilers(texto, palabras_spoilers):
    lineas = texto.splitlines()
    texto_sin_spoilers = []
    for linea in lineas:
        for spoiler in palabras_spoilers:
            if spoiler in linea:
                censura = "*" * len(spoiler)
                linea = linea.replace(spoiler, censura)
        texto_sin_spoilers.append(linea)
        texto_final = "\n".join(texto_sin_spoilers)  # join para volver a juntar las cadenas y que no quede como si fuera una lista
    print(texto_final)

spoilers = input("Ingrese las palabras que considere un spoiler, separadas por coma: ")
palabras = spoilers.replace(",", "").split()