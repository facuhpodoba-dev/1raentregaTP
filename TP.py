print("------ Bienvenido a PartyGame ------")
print("¡La mejor plataforma para jugar a lo que queres!")
print("Conecta con tus amigos para disfrutar los mejores videojuegos!")

def pedir_usuario():
    nombre_usuario = input(f"Introduzca su nombre de usuario: ")
    while nombre_usuario != "player01" and nombre_usuario != "indiedev" and nombre_usuario != "adminplat":
        if len(nombre_usuario) < 3:
            print(f"El usuario ingresado tiene que tener al menos 3 caracteres!!!")
            nombre_usuario = input(f"Introduzca su nombre de usuario nuevamente: ")
        elif len(nombre_usuario) >= 3:
            print(f"El usuario no existe...")
            nombre_usuario = input(f"Introduzca su nombre de usuario nuevamente: ")
    return nombre_usuario

def pedir_contrasena(nombre):
    contrasena_usuario = input(f"Introduzca su contraseña: ")
    while (nombre == "player01" and contrasena_usuario != "gamer123") or (nombre == "indiedev" and contrasena_usuario != "devcode456") or (nombre == "adminplat" and contrasena_usuario != "admin789"):
        if len(contrasena_usuario) < 6:
            print(f"La contraseña ingresada tiene que tener al menos 6 caracteres!!!")
            contrasena_usuario = input(f"Introduzca su contraseña nuevamente: ")
        elif len(contrasena_usuario) >= 6:
            print(f"La contraseña es incorrecta...")
            contrasena_usuario = input(f"Introduzca su contraseña nuevamente: ")
    return contrasena_usuario

def definir_tipo(nombre):
    if nombre == "player01":
        tipo_usuario = "Jugador"
    elif nombre == "indiedev":
        tipo_usuario = "Desarrolladora"
    elif nombre == "adminplat":
        tipo_usuario = "Administrador"
    return tipo_usuario


nombre = pedir_usuario()
contrasena = pedir_contrasena(nombre)
tipo = definir_tipo(nombre)

if tipo == "Jugador":
    print(f"""
    Usuario:    {nombre}
    TIPO:       {tipo}

    1. Ver perfil
    2. Explorar catálogo (simulado)
    3. Salir
    """)
    
    opcion = int(input("Selecciona una opcion (numero)"))
    horas_jugadas = 425
    cant_logros = 26
    actividad_reciente = 53
    juego_jugado = "Counter Strike 2"
    region = "Sudamerica"
    plataforma = "PC"
    nickname = "MaestroSplinter"

    match opcion:
        case 1:
            print(f"Tiempo de juego: {horas_jugadas} Horas")
            print(f"Cantidad de logros desbloqueados: {cant_logros} Logros")
            print(f"Actividad reciente: {actividad_reciente} Horas en las ultimas 2 semanas")
            print(f"Juego mas jugado: {juego_jugado} (320 Horas)")
            print(f"Región: {region}")
            print(f"Plataforma: {plataforma}")
            print(f"Nombre de usuario: {nickname}")
        case 2:
            print("""
            Empresas Desarrolladoras:
            Valve | Rockstar | Riot     
            """)
            buscar = input("Buscar Desarrolladora: ")
            match buscar:
                case "Valve":
                    print("""
                    Valve  | Counter Strike 2 | Half-Life | Left For Dead
                           |       200$       |   400$    |     340$    """)
                    eleccion = input("Elige un juego: ")
                    match eleccion:
                        case "Counter Strike 2":