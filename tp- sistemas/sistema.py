
def crear_videojuego(nombre, codigo, plataforma):
    juego = {
        "nombre": nombre,
        "codigo": codigo,
        "plataforma": plataforma,
        "generos": []
    }

    print("juego creado correctamente.")
    return juego

def listar_videojuegos(lista):
    if len(lista) == 0:
        print("No hay videojuegos cargados.")
        return
    for i in range(len(lista)):
        juego = lista[i]
        print("id:", i)
        print("Nombre:", juego["nombre"])
        print("Codigo:", juego["codigo"])
        print("Plataforma:", juego["plataforma"])
        print("Generos:", juego["generos"])

def listar_nombres_videojuegos(lista):
    if len(lista) == 0:
        print("no hay juegos cargados")
        return

    for i in range(len(lista)):
        print("ID:", i, "-", lista[i]["nombre"])

def agregar_genero(videojuego, genero):
    juego["generos"].append(genero)
    print("genero agregado correctamente")

def crear_desarrollador(nombre, empresa):
    desarrollador = {
        "nombre": nombre,
        "empresa": empresa,
        "juegos": []
    }
    print("desarrollador creado correctamente")
    return desarrollador

def listar_desarrolladores(lista):
    if len(lista) == 0:
        print("no hay desarrolladores cargados")
        return
    for i in range(len(lista)):
        desarrollador = lista[i]
        print("id:", i)
        print("Nombre:", desarrollador["nombre"])
        print("Empresa:", desarrollador["empresa"])
        print("juegos:", desarrollador["juegos"])

def agregar_juego(desarrollador, juego):
    desarrollador["juegos"].append(juego)
    print("juego agregado correctamente.")
