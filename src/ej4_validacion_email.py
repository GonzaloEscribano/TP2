def validar_email(email):
    email = input("Ingrese su email: ")
    valido = False
    if "@" in email and not email.startswith(("@", ".")) and not email.endswith(("@", ".")):
        partes_mail = email.split("@")
        if len(partes_mail[0]) >= 1:
            if "." in partes_mail[1]:
                parte_final = partes_mail[1].split(".")
                if len(parte_final[1]) >= 2:
                    print("Email válido")
                    valido = True
    if not valido:
        print("Mail no válido")