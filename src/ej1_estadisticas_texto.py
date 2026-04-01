def procesamiento_del_texto(texto):
    cantidad_encima_promedio = 0
    
    # contamos las líneas
    lineas = texto.splitlines()
    cantidad_lineas = len(lineas)

    palabras = texto.split()
    cantidad_palabras = len(palabras)
    
    promedio = round(cantidad_palabras / cantidad_lineas, 2)
    
    for linea in lineas:
        if len(linea) > promedio:
            cantidad_encima_promedio += 1
        
    print(f'''
          -Cantidad de líneas: {cantidad_lineas}
          -Cantidad de palabras: {cantidad_palabras}
          -Promedio de palabras por línea: {promedio}
          -Cantidad de líneas por encima del promedio de palabras: {cantidad_encima_promedio}
          ''')

# guardamos los textos 
texto = """Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Complex is better than complicated.
Flat is better than nested.
Sparse is better than dense.
Readability counts.
Special cases aren't special enough to break the rules.
Although practicality beats purity.
Errors should never pass silently.
Unless explicitly silenced.
In the face of ambiguity, refuse the temptation to guess.
There should be one-- and preferably only one --obvious way to do it.
Although that way may not be obvious at first unless you're Dutch.
Now is better than never.
Although never is often better than *right* now.
If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good idea.
Namespaces are one honking great idea -- let's do more of those!"""