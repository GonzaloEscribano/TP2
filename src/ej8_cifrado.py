def cifrado_cesar(texto, desplazamiento):
    nuevo_texto = ""
    for letra in texto:
        if letra.isalpha():
            # determinamos si empezamos desde 'a' o desde 'A'
            inicio = ord('a') if letra.islower() else ord('A')
            # nos da la posición de la letra
            posicion = ord(letra) - inicio
            # desplazamos cuidando que no nos dé caracteres que no son del alfabeto
            nueva_posicion = (posicion + desplazamiento) % 26
            # lo volvemos a convertir a letra
            nuevo_texto += chr(nueva_posicion + inicio)
        else:
            # si no es letra, queda igual
            nuevo_texto += letra
    print(nuevo_texto)